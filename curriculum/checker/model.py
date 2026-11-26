from dataclasses import asdict, dataclass
from enum import StrEnum
from typing import Any


class Status(StrEnum):
    PASS = "pass"
    FAIL = "fail"
    UNAVAILABLE = "unavailable"
    SKIPPED = "skipped"


@dataclass(frozen=True)
class Diagnostic:
    severity: str
    message: str
    line: int | None = None
    column: int | None = None
    code: str | None = None


@dataclass(frozen=True)
class CheckResult:
    check_id: str
    status: Status
    detail: str
    diagnostics: tuple[Diagnostic, ...] = ()


@dataclass(frozen=True)
class TestResult:
    case_id: str
    status: Status
    expected: Any = None
    actual: Any = None
    detail: str = ""


@dataclass(frozen=True)
class Handoff:
    state: str
    reason: str
    may_review_with_ai: bool
    may_change_grade: bool = False


@dataclass(frozen=True)
class Evaluation:
    language: str
    syntax: CheckResult
    tests: tuple[TestResult, ...]
    manual_case_ids: tuple[str, ...]
    handoff: Handoff

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
