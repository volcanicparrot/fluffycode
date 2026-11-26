"""Docker execution provider. Never falls back to executing learner code on the host."""

import json
import os
import shutil
import subprocess
import tempfile
import uuid
from pathlib import Path
from typing import Any
from .comparators import matches


IMAGES = {"python": "python:3.12-slim", "javascript": "node:22-slim"}
WALL_TIMEOUT_SECONDS = 15  # Includes Docker daemon and cold-container startup.
ROOT = Path(__file__).resolve().parent


class DockerSandbox:
    def __init__(self, language: str):
        if language not in IMAGES:
            raise ValueError(f"No runnable Docker adapter for {language!r}.")
        self.language = language
        self.image = os.environ.get(f"FLUFFYCODE_IMAGE_{language.upper()}", IMAGES[language])
        self.docker = shutil.which("docker")

    def execute(self, plan: dict[str, Any], source: str) -> dict[str, Any]:
        cases = plan["automated_cases"]
        if plan.get("runner_contract", {}).get("language", self.language) != self.language:
            return {case["id"]: {"status":"unavailable","detail":"Sandbox language does not match the plan."} for case in cases}
        if not self.docker:
            return {case["id"]: {"status": "unavailable", "detail": "Docker is not installed. No host execution fallback is permitted."} for case in cases}
        if plan.get("runner_contract", {}).get("protocol") != "json_function_v1":
            return {case["id"]: {"status": "unavailable", "detail": "This adapter implements json_function_v1 only."} for case in cases}

        results = {}
        # A fresh container and source mount per test prevents cross-case state leakage.
        for case in cases:
            observation = self._execute_case(source, case["input"])
            if observation.get("status") == "completed" and plan.get("preserves_input"):
                if "input_after" not in observation:
                    observation = {"status":"unavailable","detail":"Input-preservation evidence is missing."}
                elif not matches(case["input"], observation["input_after"]):
                    observation = {"status":"contract_violation","detail":"The solution changed its input, violating this task's explicit preservation rule."}
            results[case["id"]] = observation
        return results

    def _execute_case(self, source: str, input_value: Any) -> dict[str, Any]:
        container_name = "fluffycode-" + uuid.uuid4().hex
        suffix = "py" if self.language == "python" else "mjs"
        command = ["python", "-I", "-B", "/work/harness.py"] if self.language == "python" else ["node", "/work/harness.mjs"]
        with tempfile.TemporaryDirectory(prefix="fluffycode-run-") as directory:
            work = Path(directory)
            # TemporaryDirectory is mode0700 on Linux; the unprivileged container
            # needs traverse/read permission, never write permission.
            work.chmod(0o755)
            (work / f"submission.{suffix}").write_text(source, encoding="utf-8")
            (work / "input.json").write_text(json.dumps(input_value, allow_nan=False), encoding="utf-8")
            shutil.copyfile(ROOT / "harnesses" / f"harness.{suffix}", work / f"harness.{suffix}")
            args = [
                self.docker, "run", "--pull=never", "--name", container_name,
                "--network=none", "--read-only", "--cap-drop=ALL",
                "--security-opt=no-new-privileges", "--pids-limit=32",
                "--memory=128m", "--memory-swap=128m", "--cpus=0.5",
                "--user=65534:65534", "--ulimit", "nofile=64:64",
                "--ulimit", "cpu=3:3",
                "--log-driver=none", "--tmpfs=/tmp:rw,noexec,nosuid,size=16m",
                "--mount", f"type=bind,src={work.resolve()},dst=/work,readonly",
                self.image, *command,
            ]
            # A bounded output file prevents a student's print loop exhausting host RAM.
            with (work / "stdout.log").open("wb") as output, (work / "stderr.log").open("wb") as errors:
                process = subprocess.Popen(args, stdout=output, stderr=errors, shell=False)
                import time
                deadline = time.monotonic() + WALL_TIMEOUT_SECONDS
                interrupted = None
                while process.poll() is None:
                    if time.monotonic() > deadline:
                        interrupted = "The isolated run exceeded its wall-clock budget, including container startup. This is unavailable, not evidence of an incorrect answer; retry or inspect runtime health and loop termination."
                        break
                    if output.tell() + errors.tell() > 65536:
                        interrupted = "The isolated run exceeded its output limit."
                        break
                    time.sleep(0.02)
                if interrupted:
                    self._remove_container(container_name)
                    process.kill()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=3)
            self._remove_container(container_name)
            if (work / "stdout.log").stat().st_size + (work / "stderr.log").stat().st_size > 65536:
                return {"status":"unavailable","detail":"The isolated run exceeded its output limit."}
            if interrupted:
                return {"status": "unavailable", "detail": interrupted}
            with (work / "stdout.log").open("rb") as handle:
                raw = handle.read(65537)
            if process.returncode != 0:
                with (work / "stderr.log").open("rb") as handle:
                    diagnostic = handle.read(1000).decode("utf-8",errors="replace")
                return {"status": "unavailable", "detail": "The container failed to start or the runtime crashed: " + diagnostic}
            try:
                envelope = json.loads(raw)
            except (ValueError, UnicodeDecodeError):
                return {"status": "unavailable", "detail": "The runtime produced no valid structured result."}
            if not isinstance(envelope, dict):
                return {"status": "unavailable", "detail": "The runtime result envelope was not an object."}
            if envelope.get("kind") == "resource_unavailable":
                return {"status": "unavailable", "detail": envelope.get("message", "The runtime exhausted a resource limit.")[:2000]}
            if envelope.get("kind") == "student_error":
                return {"status": "runtime_error", "detail": envelope.get("message", "The learner program raised an error.")[:2000]}
            if envelope.get("kind") != "result" or "value" not in envelope:
                return {"status": "unavailable", "detail": "The runtime result envelope was incomplete."}
            observation = {"status": "completed", "actual": envelope["value"]}
            if "input_after" in envelope:
                observation["input_after"] = envelope["input_after"]
            return observation

    def _remove_container(self, name: str) -> None:
        try:
            subprocess.run([self.docker, "rm", "-f", name], capture_output=True, timeout=3, check=False, shell=False)
        except (OSError, subprocess.TimeoutExpired):
            pass
