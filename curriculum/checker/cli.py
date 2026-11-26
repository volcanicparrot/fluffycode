import argparse
import json
from pathlib import Path

from .adapters import check_source
from .plans import portfolio_plan, project_plan, task_plan
from .pipeline import evaluate_submission
from .docker_runner import DockerSandbox


def main() -> None:
    parser = argparse.ArgumentParser(description="Run deterministic, non-executing FluffyCode source diagnostics.")
    commands = parser.add_subparsers(dest="command", required=True)
    source_command = commands.add_parser("check-source", help="Parse/type-check source with an installed language adapter; never execute it.")
    source_command.add_argument("--language", required=True)
    source_command.add_argument("--source", required=True, type=Path)
    plan_command = commands.add_parser("plan", help="Inspect the machine-checkable cases for a course milestone.")
    plan_command.add_argument("--course", required=True)
    plan_command.add_argument("--milestone", required=True)
    grade = commands.add_parser("grade", help="Check an interactive exercise using an isolated Docker runtime.")
    grade.add_argument("--task", required=True)
    grade.add_argument("--language", required=True, choices=["python", "javascript"])
    grade.add_argument("--source", required=True, type=Path)
    grade_project=commands.add_parser("grade-project",help="Run only the published deterministic portion of a supported required or portfolio project.")
    grade_project.add_argument("--course",required=True)
    group=grade_project.add_mutually_exclusive_group(required=True)
    group.add_argument("--milestone")
    group.add_argument("--portfolio")
    grade_project.add_argument("--language",required=True,choices=["python","javascript"])
    grade_project.add_argument("--source",required=True,type=Path)
    args = parser.parse_args()

    if args.command == "check-source":
        result = check_source(args.language, args.source.read_text(encoding="utf-8"))
        print(json.dumps({"check_id": result.check_id, "status": result.status, "detail": result.detail, "diagnostics": [item.__dict__ for item in result.diagnostics]}, indent=2))
        raise SystemExit(0 if result.status.value == "pass" else 1 if result.status.value == "fail" else 2)

    if args.command == "grade":
        plan = task_plan(args.task, args.language)
        result = evaluate_submission(args.language, args.source.read_text(encoding="utf-8"), plan, DockerSandbox(args.language))
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2, allow_nan=False))
        raise SystemExit(0 if result.handoff.state == "review" else 1)
    if args.command == "grade-project":
        plan=project_plan(args.course,args.milestone) if args.milestone else portfolio_plan(args.course,args.portfolio)
        result=evaluate_submission(args.language,args.source.read_text(encoding="utf-8"),plan,DockerSandbox(args.language))
        value=result.to_dict()|{"execution_status":plan["execution_status"],"project_complete_after_behavior":plan["project_complete_after_behavior"],"manual_review_requirements":plan["manual_review_requirements"]}
        print(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False))
        deterministic_failure = result.syntax.status.value == "fail" or any(test.status.value == "fail" for test in result.tests)
        if deterministic_failure:
            raise SystemExit(1)
        if not plan["project_complete_after_behavior"] or not result.handoff.may_review_with_ai:
            raise SystemExit(2)
        raise SystemExit(0)
    plan = project_plan(args.course, args.milestone)
    print(json.dumps(plan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
