"""Regression coverage for conservative web evidence interpretation."""
import pytest
from scanners.web import security_headers, http_methods, robots_checker

URL = "http://127.0.0.1:3000"

@pytest.mark.parametrize("status", [401, 403, 404, 500])
def test_error_headers_are_inconclusive(monkeypatch, status):
    monkeypatch.setattr(security_headers, "safe_request",
                        lambda u: {"status": status, "headers": {}, "body": ""})
    result = security_headers.check_security_headers(URL)
    assert [f["category"] for f in result] == ["headers_unverified"]
    assert result[0]["severity"] == "informational"

@pytest.mark.parametrize("status", [403, 405, 501])
def test_failed_options_does_not_claim_method_inventory(monkeypatch, status):
    monkeypatch.setattr(http_methods, "safe_request",
                        lambda u, method: {"status": status, "headers": {"Allow": "GET"}, "body": ""})
    result = http_methods.check_http_methods(URL)[0]
    assert result["category"] == "methods_unverified"
    assert "GET" in result["evidence"]

@pytest.mark.parametrize("status,content_type", [(404,"text/plain"), (200,"text/html"), (200,"")])
def test_robots_error_or_fallback_not_directives(monkeypatch, status, content_type):
    monkeypatch.setattr(robots_checker, "safe_request", lambda u:
                        {"status": status, "headers": {"Content-Type": content_type},
                         "body": "Disallow: /private"})
    result = robots_checker.check_robots(URL)[0]
    assert result["category"] == "robots_unverified"
    assert "/private" not in result["evidence"]

def test_robots_plain_text_preserved(monkeypatch):
    monkeypatch.setattr(robots_checker, "safe_request", lambda u:
                        {"status": 200, "headers": {"content-type": "text/plain; charset=utf-8"},
                         "body": "User-agent: *\nDisallow: /ftp"})
    result = robots_checker.check_robots(URL)[0]
    assert result["category"] == "robots_metadata"
    assert "/ftp" in result["evidence"]
