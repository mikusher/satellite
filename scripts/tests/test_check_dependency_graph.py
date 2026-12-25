"""Regression tests for GitHub's asynchronous SBOM availability check."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_dependency_graph import GraphUnavailable, NoRedirect, request, verify_graph


BASE = "https://api.github.com/repos/owner/repo/dependency-graph/sbom"
REPORT = BASE + "/fetch-report/4bab1a7e-da63-4828-9488-44e0e01a7c1b"
CREATED = (201, {}, json.dumps({"sbom_url": REPORT}).encode())
PENDING = (202, {}, b"")
READY = (302, {"Location": "https://download.example/report?signature=secret"}, b"")


class DependencyGraphTest(unittest.TestCase):
    def check(self, responses, attempts=3):
        send = Mock(side_effect=responses)
        pause = Mock()
        verify_graph("owner/repo", "token", send=send, pause=pause, attempts=attempts)
        return send, pause

    def test_async_success(self):
        send, pause = self.check([CREATED, PENDING, READY])
        self.assertEqual([call.args for call in send.call_args_list], [
            (BASE + "/generate-report", "token"), (REPORT, "token"), (REPORT, "token")
        ])
        pause.assert_called_once_with(5)

    def test_immediate_success(self):
        _, pause = self.check([CREATED, READY])
        pause.assert_not_called()

    def test_generation_failure(self):
        for status in (200, 403, 404, 429, 500):
            with self.subTest(status=status), self.assertRaises(GraphUnavailable):
                self.check([(status, {}, b"")])

    def test_fetch_failure(self):
        for status in (200, 403, 404, 429, 500):
            with self.subTest(status=status), self.assertRaises(GraphUnavailable):
                self.check([CREATED, (status, {}, b"")])

    def test_timeout(self):
        with self.assertRaisesRegex(GraphUnavailable, "Timed out"):
            self.check([CREATED, PENDING, PENDING, PENDING])

    def test_untrusted_report_url(self):
        for report in ("https://evil.example/report", REPORT + "?x=1",
                       REPORT.replace("/owner/repo/", "/other/repo/")):
            send = Mock(return_value=(201, {}, json.dumps({"sbom_url": report}).encode()))
            with self.subTest(report=report), self.assertRaises(GraphUnavailable):
                verify_graph("owner/repo", "token", send=send)
            self.assertEqual(send.call_count, 1)

    def test_malformed_generation_response(self):
        for body in (b"not json", b"[]", b"{}", b'{"sbom_url":42}'):
            with self.subTest(body=body), self.assertRaises(GraphUnavailable):
                self.check([(201, {}, body)])

    def test_invalid_redirect(self):
        for location in ("", "http://download.example/report", "https://user@download.example/"):
            with self.subTest(location=location), self.assertRaises(GraphUnavailable):
                self.check([CREATED, (302, {"Location": location}, b"")])

    def test_redirect_handler_does_not_follow(self):
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, "", {}, "https://example.com/"))

    def test_transport_failure(self):
        with patch("check_dependency_graph.build_opener") as opener:
            opener.return_value.open.side_effect = TimeoutError("private detail")
            with self.assertRaisesRegex(GraphUnavailable, "^GitHub API transport failed$"):
                request(REPORT, "token")


if __name__ == "__main__":
    unittest.main()
