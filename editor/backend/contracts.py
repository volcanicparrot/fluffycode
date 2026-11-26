"""Validated, bounded source projects shared by runtime adapters."""

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import PurePosixPath


MAX_FILES = 24
MAX_FILE_BYTES = 128_000
MAX_PROJECT_BYTES = 512_000
MAX_INPUT_BYTES = 16_000
MAX_REQUEST_BYTES = 3_300_000  # JSON escaping may expand a 512 KB source project.


def valid_path(value):
    if not isinstance(value, str) or not 0 < len(value) <= 120:
        return False
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_./-]*", value):
        return False
    for part in value.split("/"):
        if not part or part.startswith(".") or part.endswith("."):
            return False
        if re.match(r"^(con|prn|aux|nul|com[1-9]|lpt[1-9])(\.|$)", part, re.I):
            return False
    return not PurePosixPath(value).is_absolute()


@dataclass(frozen=True)
class Submission:
    language: str
    entry: str
    files: dict[str, str]
    stdin: str
    action: str

    @property
    def fingerprint(self):
        data = json.dumps({"language": self.language, "entry": self.entry,
                           "files": self.files, "stdin": self.stdin, "action": self.action}, sort_keys=True)
        return hashlib.sha256(data.encode("utf-8")).hexdigest()

    @classmethod
    def parse(cls, value, language_ids):
        if not isinstance(value, dict):
            raise ValueError("The submission must be a JSON object.")
        language = value.get("language")
        if not isinstance(language, str) or language not in language_ids:
            raise ValueError("Select a language from the curriculum catalog.")
        if value.get("action") not in ("check", "run"):
            raise ValueError("Action must be check or run.")
        source_files = value.get("files")
        if not isinstance(source_files, list) or not 1 <= len(source_files) <= MAX_FILES:
            raise ValueError(f"Provide 1–{MAX_FILES} source files.")
        files = {}
        normalized = set()
        total = 0
        for file in source_files:
            if not isinstance(file, dict) or not valid_path(file.get("path")) or not isinstance(file.get("content"), str):
                raise ValueError("Each file needs a safe relative path and UTF-8 source text.")
            path, content = file["path"], file["content"]
            key = path.casefold()
            if key in normalized or any(key.startswith(other + "/") or other.startswith(key + "/") for other in normalized):
                raise ValueError("File paths collide, including letter case or directory names.")
            normalized.add(key)
            size = len(content.encode("utf-8"))
            if size > MAX_FILE_BYTES:
                raise ValueError(f"{path} exceeds the 128 KB file limit.")
            files[path] = content
            total += size
        if total > MAX_PROJECT_BYTES:
            raise ValueError("Project source exceeds 512 KB.")
        stdin = value.get("stdin", "")
        if not isinstance(stdin, str) or len(stdin.encode("utf-8")) > MAX_INPUT_BYTES:
            raise ValueError("Program input must be text of at most 16 KB.")
        entry = value.get("entry")
        if not isinstance(entry, str) or entry not in files:
            raise ValueError("The entry file must exist in the project.")
        return cls(language, entry, files, stdin, value["action"])


def result(status, message, *, phases=None, diagnostics=None, duration_ms=0):
    return {"status": status, "message": message, "phases": phases or [],
            "diagnostics": diagnostics or [], "durationMs": duration_ms}
