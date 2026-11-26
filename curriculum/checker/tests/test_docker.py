"""Run with FLUFFYCODE_DOCKER_TESTS=1 after installing the documented images."""
import inspect
import json
import os
import unittest
from pathlib import Path
import http.client
import threading

from curriculum.checker.docker_runner import DockerSandbox
from curriculum.checker.pipeline import evaluate_submission
from curriculum.checker.plans import portfolio_plan, task_plan
from curriculum.checker.service import CheckerServer


@unittest.skipUnless(os.environ.get("FLUFFYCODE_DOCKER_TESTS") == "1", "Docker execution is opt-in; core tests do not claim sandbox verification.")
class DockerIntegrationTests(unittest.TestCase):
    def test_correct_python_solutions_for_every_task(self):
        solutions=json.loads((Path(__file__).parent / "python_solutions.json").read_text(encoding="utf-8"))
        for task_id,source in solutions.items():
            with self.subTest(task=task_id):
                result = evaluate_submission("python",source,task_plan(task_id,"python"),DockerSandbox("python"))
                self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_valid_alternative_javascript_solution_is_accepted(self):
        source = "export function solve({price_cents: p, quantity: q}) { const s = q * p; return {total_cents: 100 + s, subtotal_cents: s}; }"
        result = evaluate_submission("javascript",source,task_plan("receipt","javascript"),DockerSandbox("javascript"))
        self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_correct_javascript_solutions_for_every_task(self):
        solutions=json.loads((Path(__file__).parent / "javascript_solutions.json").read_text(encoding="utf-8"))
        for task_id,source in solutions.items():
            with self.subTest(task=task_id):
                result=evaluate_submission("javascript",source,task_plan(task_id,"javascript"),DockerSandbox("javascript"))
                self.assertEqual(result.handoff.state,"review",result.to_dict())

    def test_mutating_javascript_solution_is_rejected(self):
        source="export function solve(words) { const result=[...new Set(words)]; words.splice(0); return result; }"
        result=evaluate_submission("javascript",source,task_plan("stable-unique","javascript"),DockerSandbox("javascript"))
        self.assertTrue(any(case.status=="fail" for case in result.tests),result.to_dict())

    def test_malformed_javascript_result_is_unavailable(self):
        source="export function solve(value) { process.stdout.write('garbage'); process.exit(0); }"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"automated_cases":[{"id":"malformed","input":None,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("javascript",source,plan,DockerSandbox("javascript"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())

    def test_student_cannot_forge_javascript_result_before_solve(self):
        source="process.stdout.write(JSON.stringify({kind:'result',value:1})); process.exit(0); export function solve(value) { return value; }"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"automated_cases":[{"id":"forged-js","input":1,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("javascript",source,plan,DockerSandbox("javascript"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_student_cannot_forge_python_result_or_exit_before_solve(self):
        source="import sys,os\nsys.__stdout__.write('{\"kind\":\"result\",\"value\":1}')\nos._exit(0)\ndef solve(value): return value\n"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"python"},"automated_cases":[{"id":"forged-py","input":1,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_native_python_fd_and_exit_cannot_forge_result(self):
        source="from posix import _exit\nimport os\nos.write(1,b'{\"kind\":\"result\",\"value\":1}')\n_exit(0)\ndef solve(value): return value\n"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"python"},"automated_cases":[{"id":"native-forged-py","input":1,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("python",source,plan,DockerSandbox("python"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_native_javascript_fd_cannot_forge_result(self):
        source="import fs from 'node:fs'; export function solve(value) { fs.writeSync(1, JSON.stringify({kind:'result',value:1})); process.kill(process.pid, 'SIGTERM'); return value; }"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"automated_cases":[{"id":"native-forged-js","input":1,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("javascript",source,plan,DockerSandbox("javascript"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_actual_api_to_docker_and_ai_gating(self):
        token="docker-api-regression-"+"0"*24
        server=CheckerServer(("127.0.0.1",0),token)
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        try:
            for source,passed in [("def solve(v):\n    s=v['price_cents']*v['quantity']\n    return {'subtotal_cents':s,'total_cents':s+100}\n",True),("def solve(v):\n    return 0\n",False)]:
                client=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=60)
                client.request("POST","/check",json.dumps({"task_id":"receipt","language":"python","source":source}),{"Content-Type":"application/json","Authorization":"Bearer "+token})
                response=client.getresponse()
                result=json.loads(response.read())
                client.close()
                self.assertEqual(response.status,200,result)
                self.assertEqual(result['ai_review_packet'] is not None,passed,result)
                self.assertEqual(len(result['source_sha256']),64)
                self.assertEqual(len(result['contract_sha256']),64)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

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

    def test_mutating_json_portfolio_is_rejected(self):
        source="def solve(value):\n    docs=value['documents']\n    records=[]\n    for doc in docs:\n        count=doc['tokens'].count(value['query'])\n        if count: records.append({'id':doc['id'],'count':count})\n    records.sort(key=lambda x:(-x['count'],x['id']))\n    result={'matches':records,'total_occurrences':sum(x['count'] for x in records),'documents_matched':len(records)}\n    docs.clear()\n    return result\n"
        result=evaluate_submission("python",source,portfolio_plan("python","python-portfolio-text-search-index"),DockerSandbox("python"))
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

    def test_resource_exceptions_are_unavailable_but_name_errors_fail(self):
        plan={"runner_contract":{"protocol":"json_function_v1","language":"python"},"automated_cases":[{"id":"resource","input":None,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        for exception,status in [("MemoryError","unavailable"),("RecursionError","unavailable"),("NameError","fail")]:
            with self.subTest(exception=exception):
                source=f"def solve(value):\n    raise {exception}('test classification')\n"
                result=evaluate_submission("python",source,plan,DockerSandbox("python"))
                self.assertEqual(result.tests[0].status,status,result.to_dict())
                self.assertFalse(result.handoff.may_review_with_ai)

    def test_missing_preservation_evidence_is_unavailable(self):
        source="export function solve(value) { process.stdout.write(JSON.stringify({kind:'result',value})); process.exit(0); }"
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"preserves_input":True,"automated_cases":[{"id":"missing-snapshot","input":["a"],"expected":["a"],"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        result=evaluate_submission("javascript",source,plan,DockerSandbox("javascript"))
        self.assertEqual(result.tests[0].status,"unavailable",result.to_dict())
        self.assertIn("evidence is missing",result.tests[0].detail)
        self.assertFalse(result.handoff.may_review_with_ai)

    def test_javascript_stack_exhaustion_does_not_hide_other_range_errors(self):
        plan={"runner_contract":{"protocol":"json_function_v1","language":"javascript"},"automated_cases":[{"id":"js-resource","input":None,"expected":1,"comparator":{"kind":"json_exact"}}],"manual_cases":[]}
        for source,status in [("export function solve() { function recurse() { return recurse(); } return recurse(); }","unavailable"),("export function solve() { return new Array(-1); }","fail")]:
            with self.subTest(status=status):
                result=evaluate_submission("javascript",source,plan,DockerSandbox("javascript"))
                self.assertEqual(result.tests[0].status,status,result.to_dict())
                self.assertFalse(result.handoff.may_review_with_ai)


if __name__ == "__main__":
    unittest.main()
