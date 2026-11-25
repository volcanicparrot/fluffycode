"""Run with FLUFFYCODE_DOCKER_TESTS=1 after installing the documented images."""
import inspect
import os
import unittest

from curriculum.checker.docker_runner import DockerSandbox
from curriculum.checker.oracles import reference
from curriculum.checker.pipeline import evaluate_submission
from curriculum.checker.plans import task_plan


@unittest.skipUnless(os.environ.get("FLUFFYCODE_DOCKER_TESTS") == "1", "Docker execution is opt-in; core tests do not claim sandbox verification.")
class DockerIntegrationTests(unittest.TestCase):
    def test_correct_python_solutions_for_every_task(self):
        prefix = "import re\nfrom collections import Counter\n" + inspect.getsource(reference)
        tasks = ["receipt","duration","fare","running-total","temperature","clamp","tokens","stable-unique","inventory","parse-integers","intervals","search"]
        for task_id in tasks:
            with self.subTest(task=task_id):
                source = prefix + f"\ndef solve(value):\n    return reference({task_id!r}, value)\n"
                result = evaluate_submission("python",source,task_plan(task_id,"python"),DockerSandbox("python"))
                self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_valid_alternative_javascript_solution_is_accepted(self):
        source = "export function solve({price_cents: p, quantity: q}) { const s = q * p; return {total_cents: 100 + s, subtotal_cents: s}; }"
        result = evaluate_submission("javascript",source,task_plan("receipt","javascript"),DockerSandbox("javascript"))
        self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_wrong_javascript_boundary_is_rejected(self):
        source = "export function solve(ages) { const fares = ages.map(a => a <= 12 ? 200 : a < 65 ? 500 : 300); return {fares, total_cents: fares.reduce((a,b)=>a+b,0)}; }"
        result = evaluate_submission("javascript",source,task_plan("fare","javascript"),DockerSandbox("javascript"))
        self.assertEqual(result.handoff.state,"blocked")
        self.assertTrue(any(case.status == "fail" for case in result.tests))

    def test_network_is_disabled(self):
        source = "import socket\ndef solve(value):\n    try:\n        socket.create_connection(('1.1.1.1',80),timeout=1)\n        return False\n    except OSError:\n        return True\n"
        plan = {"runner_contract":{"protocol":"json_function_v1"},"automated_cases":[{"id":"network","input":None,"expected":True,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result = evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_read_only_mount_and_unprivileged_identity(self):
        source = "import os\ndef solve(value):\n    try:\n        open('/work/submission.py','w')\n        return False\n    except OSError:\n        return os.getuid() == 65534\n"
        plan = {"runner_contract":{"protocol":"json_function_v1"},"automated_cases":[{"id":"filesystem","input":None,"expected":True,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result = evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_mutating_solution_is_rejected_even_with_correct_output(self):
        source = "def solve(value):\n    result=list(dict.fromkeys(value))\n    value.clear()\n    return result\n"
        result=evaluate_submission("python",source,task_plan("stable-unique","python"),DockerSandbox("python"))
        self.assertTrue(any(case.status=="fail" for case in result.tests),result.to_dict())
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_timeout_is_unavailable_not_a_failed_grade(self):
        source = "def solve(value):\n    while True: pass\n"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"python"},"automated_cases":[{"id":"timeout","input":None,"expected":None,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())

    def test_output_flood_is_unavailable(self):
        source = "def solve(value):\n    print('x'*100000)\n    return 1\n"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"python"},"automated_cases":[{"id":"output","input":None,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())


if __name__ == "__main__":
    unittest.main()
