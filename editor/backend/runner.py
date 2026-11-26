"""Resource bounded Docker execution. Never executes learner programs on the host."""

import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from contextlib import contextmanager

from .contracts import result
from .runtimes import ENTRY_SUFFIXES, RUNTIMES, commands


OUTPUT_LIMIT = 65_536
JOB_SECONDS = 60
COMPILE_SECONDS = 30
RUN_SECONDS = 5
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


class Capture:
    def __init__(self):
        self.stdout = bytearray()
        self.stderr = bytearray()
        self.lock = threading.Lock()
        self.exceeded = threading.Event()

    def read(self, stream, destination):
        try:
            while True:
                chunk = stream.read(2048)
                if not chunk:
                    break
                with self.lock:
                    remaining = OUTPUT_LIMIT - len(self.stdout) - len(self.stderr)
                    destination.extend(chunk[:max(0, remaining)])
                    if len(chunk) > remaining:
                        self.exceeded.set()
        except (OSError, ValueError):
            pass
        finally:
            stream.close()


def capture_command(argv, cancel, timeout, stdin=""):
    started = time.monotonic()
    if cancel.is_set() or timeout <= 0:
        return {"stdout": "", "stderr": "", "exitCode": None, "durationMs": 0}, "cancelled" if cancel.is_set() else "timeout"
    process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, shell=False, creationflags=NO_WINDOW)
    capture = Capture()
    readers = [threading.Thread(target=capture.read, args=(process.stdout, capture.stdout), daemon=True),
               threading.Thread(target=capture.read, args=(process.stderr, capture.stderr), daemon=True)]
    for reader in readers:
        reader.start()

    def write_input():
        try:
            process.stdin.write(stdin.encode("utf-8"))
            process.stdin.flush()
        except (BrokenPipeError, OSError, ValueError):
            pass
        finally:
            try:
                process.stdin.close()
            except OSError:
                pass

    writer = threading.Thread(target=write_input, daemon=True)
    writer.start()
    reason = None
    while process.poll() is None:
        if cancel.is_set():
            reason = "cancelled"
        elif capture.exceeded.is_set():
            reason = "output_limit"
        elif time.monotonic() - started > timeout:
            reason = "timeout"
        if reason:
            process.kill()
            break
        cancel.wait(0.025)
    try:
        process.wait(timeout=2)
    except subprocess.TimeoutExpired:
        process.kill()
    for reader in readers:
        reader.join(timeout=1)
    writer.join(timeout=0.1)
    if capture.exceeded.is_set() and reason is None:
        reason = "output_limit"
    with capture.lock:
        phase = {"stdout": capture.stdout.decode("utf-8", errors="replace"),
                 "stderr": capture.stderr.decode("utf-8", errors="replace"),
                 "exitCode": process.returncode,
                 "durationMs": round((time.monotonic() - started) * 1000)}
    return phase, reason


def parse_diagnostics(text, submission):
    diagnostics = []
    # GCC/Clang, javac, rustc --error-format=short, tsc and common interpreters.
    pattern = re.compile(r"(?:/workspace/)?([A-Za-z0-9_./-]+?)(?::(\d+)(?::(\d+))?|\((\d+),(\d+)\)):\s*(.*)")
    for match in pattern.finditer(text):
        path, line, column, ts_line, ts_column, message = match.groups()
        path = path.removeprefix("/workspace/").removeprefix("./")
        if path not in submission.files:
            continue
        severity = "warning" if re.search(r"\bwarning\b", message, re.I) else "error"
        diagnostics.append({"path": path, "line": int(line or ts_line), "column": int(column or ts_column or 1),
                            "severity": severity, "message": message[:3000], "source": "compiler"})
    python_files = list(re.finditer(r'File "(?:/workspace/)?([^"\n]+)", line (\d+)', text))
    if submission.language == "python" and python_files:
        anchor = next((match for match in reversed(python_files) if match[1] in submission.files), None)
        error = re.search(r"^(?:SyntaxError|IndentationError|TabError):\s*(.+)$", text, re.M)
        if anchor and error:
            diagnostics.append({"path": anchor[1], "line": int(anchor[2]), "column": 1,
                                "severity": "error", "message": error[0], "source": "python-parser"})
    return diagnostics[:100]


def docker_images():
    if not shutil.which("docker"):
        return False, set()
    try:
        process = subprocess.run(["docker", "image", "ls", "--format", "{{.Repository}}:{{.Tag}}"],
                                 capture_output=True, text=True, timeout=4, shell=False, creationflags=NO_WINDOW)
        return process.returncode == 0, set(process.stdout.splitlines()) if process.returncode == 0 else set()
    except (OSError, subprocess.TimeoutExpired):
        return False, set()


def remove_container(name):
    try:
        subprocess.run(["docker", "rm", "--force", name], stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL, timeout=5, shell=False, creationflags=NO_WINDOW)
    except (OSError, subprocess.TimeoutExpired):
        pass  # Its lifetime process also expires after 90 seconds; source mounts contain only this run.


@contextmanager
def project_directory(container_name):
    with tempfile.TemporaryDirectory(prefix="fluffycode-editor-") as directory:
        try:
            yield directory
        finally:
            # Release the bind mount before TemporaryDirectory removes the host source files.
            remove_container(container_name)


def execute(submission, cancel, container_name):
    started = time.monotonic()
    runtime = RUNTIMES[submission.language]
    if not runtime.image:
        return result("unavailable", runtime.note)
    if not submission.entry.lower().endswith(ENTRY_SUFFIXES[submission.language]):
        return result("unavailable", "Choose a matching source file as Program entry: " + ", ".join(ENTRY_SUFFIXES[submission.language]))
    if submission.action == "check" and not runtime.check:
        return result("unavailable", "A separate source checker is not implemented. " + runtime.note)
    if submission.action == "run" and not runtime.run:
        return result("unavailable", "Execution is not implemented. Use Check to compile. " + runtime.note)
    if not shutil.which("docker"):
        return result("unavailable", "Docker was not found. Install Docker with Linux containers, then deliberately build the requested runtime image. See editor/README.md.")
    checks, run, metadata = commands(submission)
    phases = []
    deadline = started + JOB_SECONDS

    def finish(status, message):
        output = "\n".join(phase["stderr"] + "\n" + phase["stdout"] for phase in phases if phase["name"] == "compile")
        return result(status, message, phases=phases, diagnostics=parse_diagnostics(output, submission),
                      duration_ms=round((time.monotonic() - started) * 1000))

    def invoke(argv, name, seconds, stdin=""):
        phase, reason = capture_command(argv, cancel, min(seconds, max(0, deadline - time.monotonic())), stdin)
        phase["name"] = name
        return phase, reason

    try:
        with project_directory(container_name) as directory:
            root = Path(directory)
            # mkdtemp is mode 0700 on Linux, often owned by a different host UID
            # than the non-root container. This directory contains only this run.
            root.chmod(0o755)
            for path, content in {**submission.files, **metadata}.items():
                target = root.joinpath(*path.split("/"))
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8", newline="\n")
                target.chmod(0o644)
            root.joinpath(".fluffycode", "build").mkdir(parents=True, exist_ok=True)
            for target in root.rglob("*"):
                if target.is_dir():
                    target.chmod(0o755)
            argv = ["docker", "run", "--rm", "--detach", "--pull=never", "--name", container_name,
                    "--network=none", "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                    "--user=1000:1000", f"--memory={runtime.memory}m", f"--memory-swap={runtime.memory}m",
                    "--cpus=1", "--pids-limit=96", "--ulimit=nofile=256:256", "--ulimit=fsize=16777216:16777216",
                    "--tmpfs=/tmp:rw,exec,nosuid,nodev,size=128m,mode=1777",
                    "--tmpfs=/workspace:rw,exec,nosuid,nodev,size=64m,mode=1777",
                    "--mount", f"type=bind,source={root.resolve()},target=/source,readonly",
                    "--workdir=/workspace", "--env=HOME=/tmp", "--env=TMPDIR=/tmp", "--env=LANG=C.UTF-8",
                    "--env=PYTHONDONTWRITEBYTECODE=1", "--env=GOCACHE=/tmp/go-cache", "--env=GO111MODULE=off",
                    "--env=GOPROXY=off", "--env=GOSUMDB=off", "--env=DOTNET_CLI_HOME=/tmp",
                    "--env=DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1", "--env=DOTNET_CLI_TELEMETRY_OPTOUT=1",
                    "--env=JULIA_DEPOT_PATH=/tmp/julia", "--env=ERL_FLAGS=+S 1:1 +A 1",
                    "--entrypoint=/bin/sh", runtime.image, "-c", "exec sleep 90"]
            setup, reason = invoke(argv, "compile", 10)
            if reason or setup["exitCode"] != 0:
                return finish(reason or "unavailable", "The runtime could not start. Build " + runtime.image + " and start Docker. " + setup["stderr"][:2000])
            prefix = ["docker", "exec", "--workdir=/workspace", container_name]
            copied, reason = invoke([*prefix, "cp", "-R", "/source/.", "/workspace/"], "compile", 5)
            if reason or copied["exitCode"] != 0:
                return finish(reason or "unavailable", "Could not stage the project in its sandbox. " + copied["stderr"][:2000])
            for command in checks:
                phase, reason = invoke([*prefix, *command], "compile", COMPILE_SECONDS)
                phases.append(phase)
                if reason:
                    return finish(reason, "Compilation stopped: " + reason.replace("_", " ") + ".")
                if phase["exitCode"] in (125, 126, 127):
                    return finish("unavailable", "The compiler image is missing a required tool or could not execute it.")
                if phase["exitCode"] in (137, 139):
                    return finish("resource_limit", "The compiler was killed or crashed; no learner failure was inferred.")
                if phase["exitCode"] != 0:
                    return finish("compile_error", "The source did not pass its compiler/parser check. See Problems and compiler output.")
            if submission.action == "check":
                return finish("success", "Compiler/parser checks completed. This does not prove runtime behavior or lesson mastery.")
            if run is None:
                return finish("unavailable", runtime.note)
            # -i is passed to docker exec, not to the learner command.
            phase, reason = invoke(["docker", "exec", "-i", "--workdir=/workspace", container_name, *run], "run", RUN_SECONDS, submission.stdin)
            phases.append(phase)
            if reason:
                return finish(reason, "Execution stopped: " + reason.replace("_", " ") + ".")
            if phase["exitCode"] in (125, 126, 127):
                return finish("unavailable", "The runtime could not execute the program. See runtime output.")
            if phase["exitCode"] in (137, 139):
                return finish("resource_limit", "The program was killed or crashed, possibly due to its resource limit.")
            if phase["exitCode"] != 0:
                return finish("runtime_error", f"The program exited with code {phase['exitCode']}.")
            return finish("success", "Execution completed. This is a playground run, not a lesson grade.")
    except (OSError, ValueError) as error:
        return finish("unavailable", "The compiler provider could not complete the request: " + str(error)[:1000])
