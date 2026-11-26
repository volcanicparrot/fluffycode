import ast
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from .model import CheckResult, Diagnostic, Status


MAX_SOURCE_BYTES = 256_000
COMPILER_TIMEOUT_SECONDS = 8


def _output_diagnostic(output: str, code: str) -> tuple[Diagnostic, ...]:
    message = output.strip()[:4000] or "The language tool reported an error without a diagnostic."
    return (Diagnostic(severity="error", message=message, code=code),)


def _temp_environment(directory: str) -> dict[str, str]:
    env = {"PATH": os.environ.get("PATH", ""), "TEMP": directory, "TMP": directory}
    for name in ("SystemRoot", "SystemDrive"):
        if os.environ.get(name):
            env[name] = os.environ[name]
    return env


def _run_tool(command: list[str], *, cwd: str, code: str) -> CheckResult:
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            env=_temp_environment(cwd),
            capture_output=True,
            text=True,
            timeout=COMPILER_TIMEOUT_SECONDS,
            check=False,
            shell=False,
        )
    except subprocess.TimeoutExpired:
        return CheckResult(code, Status.UNAVAILABLE, "The local parser/compiler exceeded its time limit; no learner failure was inferred.")
    except OSError as error:
        return CheckResult(code, Status.UNAVAILABLE, f"The local parser/compiler could not start: {error}")

    output = "\n".join(part for part in (result.stdout, result.stderr) if part).strip()
    if result.returncode:
        normalized = output.casefold()
        infrastructure_markers = (
            "internal error", "internal compiler error", "compiler panic",
            "out of memory", "heap out of memory", "fatal error",
        )
        if result.returncode < 0 or any(marker in normalized for marker in infrastructure_markers):
            return CheckResult(code, Status.UNAVAILABLE, "The local checker process crashed or reported an internal/resource error; no learner failure was inferred.")
        return CheckResult(code, Status.FAIL, "The source did not pass the deterministic syntax/type check.", _output_diagnostic(output, code))
    warnings = ()
    if output:
        warnings = (Diagnostic(severity="warning", message=output[:4000], code=code),)
    return CheckResult(code, Status.PASS, "The local syntax/type check passed.", warnings)


def check_source(language: str, source: str) -> CheckResult:
    language = language.casefold().replace("_", "-")
    try:
        source_size = len(source.encode("utf-8"))
    except UnicodeEncodeError:
        return CheckResult("source-encoding", Status.UNAVAILABLE, "Source contains invalid Unicode scalar values; submit UTF-8 text.")
    if source_size > MAX_SOURCE_BYTES:
        return CheckResult("source-size", Status.UNAVAILABLE, f"Source exceeds the {MAX_SOURCE_BYTES}-byte local check limit.")

    if language == "python":
        try:
            compile(source, "<submission>", "exec", dont_inherit=True)
        except SyntaxError as error:
            diagnostic = Diagnostic(
                severity="error",
                message=error.msg,
                line=error.lineno,
                column=error.offset,
                code="python-syntax",
            )
            return CheckResult("python-syntax", Status.FAIL, "Python rejected the source syntax.", (diagnostic,))
        except (MemoryError, RecursionError, ValueError):
            return CheckResult("python-parser-limit", Status.UNAVAILABLE, "The parser could not assess this source within its complexity limits.")
        return CheckResult("python-syntax", Status.PASS, "Python parsed the source; names, types, and behavior were not checked.")

    tool = None
    suffix = None
    command: list[str] | None = None
    if language in ("javascript", "js"):
        tool, suffix = shutil.which("node"), ".mjs"
        if tool:
            command = [tool, "--check"]
    elif language in ("typescript", "ts"):
        tool, suffix = shutil.which("tsc"), ".ts"
        if tool:
            command = [tool, "--noEmit", "--strict", "--pretty", "false", "--noResolve", "--target", "ES2022", "--module", "ESNext"]
    elif language == "java":
        return CheckResult("java-contract", Status.UNAVAILABLE, "Java requires an explicit source filename, package, and classpath contract before compilation; a guessed filename could cause a false failure.")
    else:
        return CheckResult("language-adapter", Status.UNAVAILABLE, f"No deterministic local source adapter is registered for {language!r}.")

    if not tool or not suffix or not command:
        return CheckResult(f"{language}-toolchain", Status.UNAVAILABLE, f"The required local checker for {language!r} is not installed.")

    with tempfile.TemporaryDirectory(prefix="fluffycode-check-") as temp_dir:
        source_path = Path(temp_dir) / f"Submission{suffix}"
        source_path.write_text(source, encoding="utf-8")
        if language == "java":
            command.extend([temp_dir, str(source_path)])
        elif language in ("typescript", "ts"):
            command.append(str(source_path))
        else:
            command.append(str(source_path))
        return _run_tool(command, cwd=temp_dir, code=f"{language}-syntax")


def validate_python_ast(source: str) -> bool:
    """Parse-only helper used by course-authored syntax regressions."""
    try:
        ast.parse(source)
    except SyntaxError:
        return False
    return True
