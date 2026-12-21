import unittest

import check_demos as cd


class CheckDemosTest(unittest.TestCase):
    def test_text_and_json_expectations(self):
        page = cd.Check("site", "https://example.org", expect_text="HomeBase")
        self.assertEqual(cd.evaluate(page, 200, b"<title>HomeBase</title>"), (True, "ok"))
        self.assertFalse(cd.evaluate(page, 200, b"maintenance")[0])
        self.assertEqual(cd.evaluate(page, 503, b""), (False, "HTTP 503"))

        api = cd.Check("api", "https://example.org", expect_json=lambda b: b.get("status") == "UP")
        self.assertTrue(cd.evaluate(api, 200, b'{"status":"UP"}')[0])
        self.assertEqual(cd.evaluate(api, 200, b"<html>"), (False, "response is not JSON"))

    def test_one_retry_covers_a_cold_start(self):
        answers = iter([TimeoutError("timed out"), (200, b"ok")])

        def fetcher(url, timeout):
            answer = next(answers)
            if isinstance(answer, Exception):
                raise answer
            return answer

        result = cd.run(cd.Check("site", "https://example.org"), fetcher=fetcher, sleep=lambda s: None)
        self.assertTrue(result.ok)
        self.assertEqual(result.attempts, 2)

    def test_a_failure_after_the_retry_is_reported(self):
        result = cd.run(cd.Check("site", "https://example.org"), fetcher=lambda u, t: (500, b""),
                        sleep=lambda s: None)
        self.assertFalse(result.ok)
        self.assertIn("❌", cd.report([result]))

    def test_optional_failures_are_marked_but_do_not_fail_the_run(self):
        result = cd.Result(cd.Check("app", "https://example.org", required=False), False, None, 1.0, "asleep")
        self.assertIn("⚠️", cd.report([result]))


if __name__ == "__main__":
    unittest.main()
