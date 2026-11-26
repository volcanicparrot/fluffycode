import json
import unittest
from copy import deepcopy

from curriculum.checker.comparators import matches
from curriculum.checker.oracles import reference
from curriculum.checker.plans import CURRICULUM_ROOT, task_plan


class TaskOracleTests(unittest.TestCase):
    def test_all_published_cases_against_independent_reference(self):
        bank = json.loads((CURRICULUM_ROOT / "data" / "interactive-tasks.json").read_text(encoding="utf-8"))
        for task in bank["tasks"]:
            for case in task["cases"]:
                with self.subTest(task=task["id"], input=case["input"]):
                    original = deepcopy(case["input"])
                    actual = reference(task["id"], case["input"])
                    self.assertTrue(matches(case["expected"], actual, absolute_tolerance=task.get("absolute_tolerance")))
                    self.assertEqual(case["input"], original)

    def test_cases_kill_constant_first_result_mutant_for_every_task(self):
        bank = json.loads((CURRICULUM_ROOT / "data" / "interactive-tasks.json").read_text(encoding="utf-8"))
        for task in bank["tasks"]:
            with self.subTest(task=task["id"]):
                first = task["cases"][0]["expected"]
                self.assertTrue(any(not matches(case["expected"],first) for case in task["cases"][1:]))

    def test_task_plan_has_explicit_execution_contract(self):
        plan = task_plan("receipt", "python")
        self.assertEqual(plan["runner_contract"]["protocol"], "json_function_v1")
        self.assertEqual(len(plan["automated_cases"]),8)

    def test_unseen_fare_boundaries(self):
        for age in range(121):
            actual = reference("fare", [age])
            expected = 200 if age <= 11 else 500 if age <= 64 else 300
            self.assertEqual(actual["fares"],[expected])

    def test_temperature_roundtrip_property(self):
        for c in [-273.15,-40,-1.25,0,17.5,100,999]:
            f = reference("temperature", {"direction":"c_to_f","values":[c]})
            back = reference("temperature", {"direction":"f_to_c","values":f})
            self.assertAlmostEqual(back[0],c,places=6)


if __name__ == "__main__":
    unittest.main()
