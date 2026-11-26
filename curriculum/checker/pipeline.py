from typing import Any, Protocol
from math import isfinite

from .adapters import check_source
from .comparators import matches
from .model import CheckResult, Evaluation, Handoff, Status, TestResult


class SandboxExecutor(Protocol):
    """Production implementations must isolate source, network, files, CPU, memory, and time."""

    def execute(self, plan: dict[str, Any], source: str) -> dict[str, Any]:
        """Return case IDs mapped to {status: completed|unavailable, actual: JSON value}."""
        ...


def evaluate_submission(
    language: str,
    source: str,
    plan: dict[str, Any],
    sandbox: SandboxExecutor | None = None,
) -> Evaluation:
    declared_language = (plan.get("runner_contract") or {}).get("language")
    plan_error = None
    seen_ids = set()
    for case in plan.get("automated_cases", []):
        comparator = case.get("comparator", {})
        tolerance = comparator.get("absolute_tolerance")
        if not isinstance(case.get("id"), str) or case["id"] in seen_ids or "expected" not in case or "input" not in case:
            plan_error = "A trusted case is missing its input/expected value or has an invalid/duplicate ID."
            break
        seen_ids.add(case["id"])
        if comparator.get("kind") != "json_exact":
            plan_error = "The plan requests an unsupported comparator."
            break
        if tolerance is not None and (type(tolerance) not in (int,float) or not isfinite(tolerance) or tolerance < 0):
            plan_error = "The plan's numeric tolerance is invalid."
            break
    if plan_error:
        syntax = CheckResult("assessment-plan",Status.UNAVAILABLE,plan_error)
    elif declared_language and declared_language != language:
        syntax = CheckResult("language-contract",Status.UNAVAILABLE,"The selected language does not match this execution plan.")
    else:
        syntax = check_source(language, source)
    machine_cases = plan.get("automated_cases", [])
    manual_case_ids = tuple(case.get("id", "manual-case-unspecified") for case in plan.get("manual_cases", []))
    results: list[TestResult] = []

    if syntax.status != Status.PASS:
        results.extend(TestResult(case.get("id",f"invalid-case-{index}"), Status.SKIPPED, detail="Source and assessment plan must pass deterministic checks before behavior runs.") for index,case in enumerate(machine_cases))
    elif not machine_cases:
        results.append(TestResult("behavior-suite", Status.UNAVAILABLE, detail="No structured behavior cases are available for this project."))
    elif not plan.get("runner_contract"):
        results.extend(TestResult(case["id"], Status.UNAVAILABLE, case.get("expected"), detail="This project needs an explicit input/entrypoint/output contract before a sandbox can run it.") for case in machine_cases)
    elif sandbox is None:
        results.extend(TestResult(case["id"], Status.UNAVAILABLE, case.get("expected"), detail="No isolated execution provider is configured; learner code was not run.") for case in machine_cases)
    else:
        try:
            observations = sandbox.execute(plan, source)
        except Exception as error:
            observations = {}
            runner_error = f"Sandbox provider failed: {type(error).__name__}. No learner failure was inferred."
        else:
            runner_error = ""
        for case in machine_cases:
            observation = observations.get(case["id"])
            if runner_error:
                results.append(TestResult(case["id"], Status.UNAVAILABLE, case.get("expected"), detail=runner_error))
            elif observation and observation.get("status") in ("runtime_error", "contract_violation"):
                results.append(TestResult(case["id"], Status.FAIL, case.get("expected"), detail=observation.get("detail", "A reproducible runtime error occurred on this valid case.")))
            elif not observation or observation.get("status") != "completed" or "actual" not in observation:
                detail = (observation or {}).get("detail", "The sandbox did not return a completed observation for this case.")
                results.append(TestResult(case["id"], Status.UNAVAILABLE, case.get("expected"), detail=detail))
            else:
                actual = observation["actual"]
                tolerance = case.get("comparator", {}).get("absolute_tolerance")
                passed = matches(case.get("expected"), actual, absolute_tolerance=tolerance)
                results.append(TestResult(case["id"], Status.PASS if passed else Status.FAIL, case.get("expected"), actual, "Output matched the contract." if passed else "Completed output differed from the published contract."))

    statuses = [syntax.status, *(result.status for result in results)]
    if any(status in (Status.UNAVAILABLE, Status.SKIPPED) for status in statuses):
        handoff = Handoff("blocked", "AI review waits until every deterministic stage has a result.", may_review_with_ai=False)
    elif any(status == Status.FAIL for status in statuses):
        handoff = Handoff("blocked", "Repair deterministic failures before AI review. Compiler messages and failing examples provide immediate feedback.", may_review_with_ai=False)
    else:
        handoff = Handoff("review", "All deterministic checks passed; AI may review reasoning and explainability.", may_review_with_ai=True)

    return Evaluation(language=language, syntax=syntax, tests=tuple(results), manual_case_ids=manual_case_ids, handoff=handoff)
