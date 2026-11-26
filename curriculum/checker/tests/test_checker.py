import unittest
from unittest.mock import patch

from curriculum.checker.adapters import check_source
from curriculum.checker.comparators import matches
from curriculum.checker.model import Status
from curriculum.checker.pipeline import evaluate_submission
from curriculum.checker.plans import portfolio_plan, project_plan


class CheckerTests(unittest.TestCase):
    def test_python_syntax_passes_without_execution(self):
        self.assertEqual(check_source("python", "print('not executed')").status, Status.PASS)

    def test_python_syntax_failure_has_location(self):
        result = check_source("python", "if True print('broken')")
        self.assertEqual(result.status, Status.FAIL)
        self.assertEqual(result.diagnostics[0].line, 1)

    def test_checker_process_signal_is_unavailable_not_learner_failure(self):
        import subprocess
        with patch("curriculum.checker.adapters.shutil.which", return_value="/fake/node"), patch("curriculum.checker.adapters.subprocess.run", return_value=subprocess.CompletedProcess([], -9, "", "")):
            result=check_source("javascript","export const answer = 42;")
        self.assertEqual(result.status,Status.UNAVAILABLE)

    def test_checker_internal_compiler_error_is_unavailable(self):
        import subprocess
        with patch("curriculum.checker.adapters.shutil.which", return_value="/fake/node"), patch("curriculum.checker.adapters.subprocess.run", return_value=subprocess.CompletedProcess([], 2, "", "Internal compiler error")):
            result=check_source("javascript","export const answer = 42;")
        self.assertEqual(result.status,Status.UNAVAILABLE)

    def test_missing_language_tool_is_unavailable(self):
        with patch("curriculum.checker.adapters.shutil.which", return_value=None):
            result = check_source("typescript", "const answer: number = 42;")
        self.assertEqual(result.status, Status.UNAVAILABLE)

    def test_exact_comparison_does_not_coerce_boolean_to_integer(self):
        self.assertFalse(matches(1, True))

    def test_tolerance_only_applies_when_explicit(self):
        self.assertFalse(matches(1.0, 1.0001))
        self.assertTrue(matches(1.0, 1.0001, absolute_tolerance=0.001))

    def test_enormous_integer_does_not_crash_tolerance_comparison(self):
        self.assertFalse(matches(1.0,10**400,absolute_tolerance=0.000001))

    def test_lone_surrogate_is_unavailable(self):
        self.assertEqual(check_source("python",chr(0xD800)).status,Status.UNAVAILABLE)

    def test_parser_resource_failure_is_unavailable(self):
        with patch("builtins.compile",side_effect=MemoryError):
            self.assertEqual(check_source("python","x=1").status,Status.UNAVAILABLE)

    def test_language_mismatch_cannot_reach_ai(self):
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"automated_cases":[],"manual_cases":[]}
        result=evaluate_submission("python","x=1",plan)
        self.assertEqual(result.syntax.status,Status.UNAVAILABLE)
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_project_plan_keeps_prose_cases_manual(self):
        plan = project_plan("python", "python-m01")
        self.assertTrue(plan["automated_cases"])
        self.assertIsInstance(plan["manual_cases"], list)
        self.assertEqual(plan["execution_status"], "partial_behavior_only")
        self.assertFalse(plan["project_complete_after_behavior"])

    def test_project_plans_preserve_explicit_input_invariants(self):
        milestone=project_plan("python","python-m04")
        portfolio=portfolio_plan("python","python-portfolio-text-search-index")
        self.assertTrue(milestone["preserves_input"])
        self.assertTrue(portfolio["preserves_input"])

    def test_python_inventory_and_csv_projects_have_partial_behavior_contracts(self):
        for milestone_id in ("python-m05", "python-m06"):
            with self.subTest(milestone_id=milestone_id):
                plan = project_plan("python", milestone_id)
                self.assertEqual(plan["runner_contract"]["protocol"], "json_function_v1")
                self.assertGreaterEqual(len(plan["automated_cases"]), 2)
                self.assertTrue(plan["manual_cases"])
                self.assertFalse(plan["project_complete_after_behavior"])

    def test_ai_handoff_is_blocked_when_runner_is_unavailable(self):
        plan = {
            "runner_contract": {"protocol": "test"},
            "automated_cases": [{"id": "case-1", "input":None, "expected": 2, "comparator": {"kind": "json_exact"}}],
            "manual_cases": [],
        }
        result = evaluate_submission("python", "result = 2", plan)
        self.assertEqual(result.tests[0].status, Status.UNAVAILABLE)
        self.assertEqual(result.handoff.state, "blocked")
        self.assertFalse(result.handoff.may_change_grade)

    def test_ai_stays_blocked_after_a_completed_failure(self):
        class CompletedSandbox:
            def execute(self, plan, source):
                return {"case-1": {"status": "completed", "actual": 3}}

        plan = {
            "runner_contract": {"protocol": "test"},
            "automated_cases": [{"id": "case-1", "input":None, "expected": 2, "comparator": {"kind": "json_exact"}}],
            "manual_cases": [],
        }
        result = evaluate_submission("python", "result = 3", plan, CompletedSandbox())
        self.assertEqual(result.tests[0].status, Status.FAIL)
        self.assertEqual(result.handoff.state, "blocked")
        self.assertFalse(result.handoff.may_review_with_ai)
        self.assertFalse(result.handoff.may_change_grade)


if __name__ == "__main__":
    unittest.main()
