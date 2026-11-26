import json
from pathlib import Path
from typing import Any
from .generated_cases import generated_cases


CURRICULUM_ROOT = Path(__file__).resolve().parents[1]


def _is_machine_value(value: Any) -> bool:
    # Prose oracles require editorial normalization; they are never guessed into tests.
    return value is None or isinstance(value, (bool, int, float, list, dict))


def project_plan(course_id: str, milestone_id: str) -> dict[str, Any]:
    course_path = CURRICULUM_ROOT / "data" / "courses" / f"{course_id}.json"
    course = json.loads(course_path.read_text(encoding="utf-8"))
    milestone = next((m for m in course["milestones"] if m["id"] == milestone_id), None)
    if milestone is None:
        raise ValueError(f"Unknown milestone {milestone_id!r} for {course_id!r}.")

    project = milestone["project"]
    automated: list[dict[str, Any]] = []
    manual: list[dict[str, str]] = []
    for index, case in enumerate(project.get("acceptance_cases", []), start=1):
        case_id = f"{project['id']}-case-{index:02d}"
        if "input" in case and "expected" in case and (case.get("oracle_kind") == "json_value" or (case.get("oracle_kind") is None and _is_machine_value(case["expected"]))):
            automated.append({
                "id": case_id,
                "input": case["input"],
                "expected": case["expected"],
                "comparator": {
                    "kind": "json_exact",
                    "absolute_tolerance": case.get("absolute_tolerance"),
                },
                "tags": ["required"],
            })
        else:
            manual.append({
                "id": case_id,
                "reason": "The acceptance oracle is prose or lacks a structured input; an author must define it before automation.",
            })

    runner_contract=project.get("runner_contract")
    manual_requirements=project.get("manual_review_requirements", [])
    manual.extend({"id":project["id"]+f"-manual-{index:02d}","requirement":requirement} for index,requirement in enumerate(manual_requirements,1))
    return {
        "schema_version": "1.0.0",
        "course_id": course_id,
        "milestone_id": milestone_id,
        "project_id": project["id"],
        "language_kind": course["language_kind"],
        "toolchain_target": course["toolchain_target"],
        "runner_contract": runner_contract,
        "execution_status": "partial_behavior_only" if runner_contract else "runner_contract_required",
        "project_complete_after_behavior": False if manual else True,
        "preserves_input": bool(project.get("preserves_input", False)),
        "manual_review_requirements": manual_requirements,
        "automated_cases": automated,
        "manual_cases": manual,
    }


def portfolio_plan(course_id: str, portfolio_id: str) -> dict[str, Any]:
    course_path=CURRICULUM_ROOT/"data"/"courses"/f"{course_id}.json"
    course=json.loads(course_path.read_text(encoding="utf-8"))
    project=next((item for item in course.get("portfolio_projects",[]) if item.get("id")==portfolio_id),None)
    if project is None:
        raise ValueError(f"Unknown portfolio project {portfolio_id!r} for {course_id!r}.")
    automated=[];manual=[]
    for index,case in enumerate(project.get("acceptance_cases",[]),1):
        case_id=f"{project['id']}-case-{index:02d}"
        if "input" in case and "expected" in case and (case.get("oracle_kind")=="json_value" or (case.get("oracle_kind") is None and _is_machine_value(case["expected"]))):
            automated.append({"id":case_id,"input":case["input"],"expected":case["expected"],"comparator":{"kind":"json_exact","absolute_tolerance":case.get("absolute_tolerance")},"tags":case.get("tags",["required"])})
        else:
            manual.append({"id":case_id,"reason":"The native portfolio case still needs its domain-specific adapter and must not be inferred from prose."})
    manual.extend({"id":project["id"]+f"-manual-{index:02d}","requirement":requirement} for index,requirement in enumerate(project.get("deliverables",[]),1) if "explanation" in requirement.lower() or "unseen" in requirement.lower() or "prediction" in requirement.lower())
    runner=project.get("runner_contract") if course_id in ("python","javascript") and project.get("runner_contract",{}).get("protocol")=="json_function_v1" else None
    return {"schema_version":"1.0.0","course_id":course_id,"project_id":project["id"],"project_title":project["title"],"language_kind":course["language_kind"],"runner_contract":runner,"execution_status":"partial_behavior_only" if runner else "runner_contract_required","project_complete_after_behavior":not manual if runner else False,"preserves_input":bool(project.get("preserves_input",False)),"manual_review_requirements":manual,"automated_cases":automated,"manual_cases":manual}


def task_plan(task_id: str, language: str) -> dict[str, Any]:
    bank = json.loads((CURRICULUM_ROOT / "data" / "interactive-tasks.json").read_text(encoding="utf-8"))
    if language not in bank["supported_execution_languages"]:
        raise ValueError(f"No execution provider is enabled for {language!r}.")
    task = next((item for item in bank["tasks"] if item["id"] == task_id), None)
    if task is None:
        raise ValueError(f"Unknown interactive task: {task_id!r}")
    return {
        "schema_version": "1.0.0", "task_id": task_id,
        "contract": task["contract"], "domain": task["domain"],
        "preserves_input": task.get("preserves_input", False),
        "runner_contract": {"protocol": bank["transport"], "language": language},
        "automated_cases": [
            {"id": f"{task_id}-case-{index:02d}", "input": case["input"], "expected": case["expected"], "tags": case["tags"], "comparator": {"kind": "json_exact", "absolute_tolerance": task.get("absolute_tolerance")}}
            for index,case in enumerate(task["cases"],1)
        ] + generated_cases(task_id),
        "manual_cases": [{"id": task_id + "-explanation", "reason": "After deterministic checks, review decomposition and the learner's independent explanation."}],
    }
