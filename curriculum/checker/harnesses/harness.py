"""Runs only inside the unprivileged per-case container."""
import contextlib
import importlib.util
import json
import sys


def main():
    output = sys.stdout
    try:
        with contextlib.redirect_stdout(sys.stderr):
            spec = importlib.util.spec_from_file_location("submission", "/work/submission.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            with open("/work/input.json", encoding="utf-8") as handle:
                fixture = json.load(handle)
            value = module.solve(fixture)
        payload = {"kind": "result", "value": value, "input_after": fixture}
        serialized = json.dumps(payload, allow_nan=False)
    except (MemoryError, RecursionError):
        serialized = '{"kind":"resource_unavailable","message":"The Python runtime exceeded its memory or recursion limits; no incorrect answer was inferred."}'
    except BaseException as error:
        serialized = json.dumps({"kind": "student_error", "message": f"{type(error).__name__}: {error}"})
    output.write(serialized)


main()
