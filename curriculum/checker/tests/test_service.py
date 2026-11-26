import http.client
import json
import threading
import unittest
from unittest.mock import patch

from curriculum.checker.model import CheckResult, Evaluation, Handoff, Status, TestResult
from curriculum.checker.service import CheckerServer


class ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.token = "test-only-token-" + "0" * 24
        cls.server = CheckerServer(("127.0.0.1",0),cls.token)
        cls.thread = threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def post(self, value, token=None):
        client=http.client.HTTPConnection("127.0.0.1",self.server.server_port,timeout=3)
        headers={"Content-Type":"application/json"}
        if token is not None:
            headers["Authorization"]="Bearer "+token
        client.request("POST","/check",json.dumps(value),headers)
        response=client.getresponse()
        status,body=response.status,json.loads(response.read())
        client.close()
        return status,body

    def test_authentication_precedes_grading(self):
        with patch("curriculum.checker.service.evaluate_submission") as evaluate:
            status,_=self.post({"source":"x=1"})
        self.assertEqual(status,401)
        evaluate.assert_not_called()

    def test_invalid_unicode_source_returns_bad_request(self):
        status,body=self.post({"task_id":"receipt","language":"python","source":chr(0xD800)},self.token)
        self.assertEqual(status,400)
        self.assertEqual(body["error"],"invalid_request")

    def test_non_ascii_authorization_is_unauthorized(self):
        with patch("curriculum.checker.service.evaluate_submission") as evaluate:
            status,body=self.post({"source":"x=1"},"\u00e9")
        self.assertEqual(status,401)
        self.assertEqual(body["error"],"unauthorized")
        evaluate.assert_not_called()

    def test_unknown_task_cannot_supply_own_expected_answers(self):
        status,_=self.post({"task_id":"invented","language":"python","source":"x=1","expected":True},self.token)
        self.assertEqual(status,400)

    def test_unsupported_runtime_is_explicitly_unavailable(self):
        status,body=self.post({"task_id":"receipt","language":"rust","source":"fn main() {}"},self.token)
        self.assertEqual(status,422)
        self.assertEqual(body["status"],"unavailable")

    def test_ai_packet_is_only_returned_after_passing(self):
        for passed in (False,True):
            with self.subTest(passed=passed):
                evaluation=Evaluation("python",CheckResult("syntax",Status.PASS,"parsed"),(TestResult("case",Status.PASS if passed else Status.FAIL),),("explanation",),Handoff("review" if passed else "blocked","test",passed))
                with patch("curriculum.checker.service.evaluate_submission",return_value=evaluation):
                    status,body=self.post({"task_id":"receipt","language":"python","source":"x=1"},self.token)
                self.assertEqual(status,200)
                self.assertEqual(body["ai_review_packet"] is not None,passed)
                self.assertEqual(len(body["source_sha256"]),64)
                self.assertEqual(len(body["contract_sha256"]),64)

    def test_project_selector_uses_trusted_contract_and_keeps_manual_gate(self):
        source="def solve(value):\n    return {'subtotal_cents':value['price_cents']*value['quantity'],'total_cents':value['price_cents']*value['quantity']+100}\n"
        status,body=self.post({"course_id":"python","milestone_id":"python-m01","language":"python","source":source},self.token)
        self.assertEqual(status,200,body)
        self.assertEqual(body["project_completion_status"],"behavior_and_manual_review_required")
        self.assertIsNone(body["ai_review_packet"])
        self.assertEqual(body["execution_status"],"partial_behavior_only")

    def test_project_selector_rejects_caller_oracle_and_ambiguous_ids(self):
        status,_=self.post({"course_id":"python","milestone_id":"python-m01","task_id":"receipt","language":"python","source":"x=1","expected":True},self.token)
        self.assertEqual(status,400)


if __name__ == "__main__":
    unittest.main()
