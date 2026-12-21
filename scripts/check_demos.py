"""Checks that the public portfolio demos answer and work.

Run by .github/workflows/demo-checks.yml twice a day, and by hand with `python scripts/check_demos.py`.

Free hosts put idle services to sleep (Render after 15 minutes, Streamlit after days without visitors).
A check is one ordinary visit: it may wake a service, then the service goes back to sleep. Two visits a
day do not keep anything awake, so the hosts' free-tier limits still apply as intended.

Each check allows a generous timeout for a cold start and retries once. The workflow fails, and GitHub
emails the repository owner, when a required check fails.
"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Callable

USER_AGENT = "beaprogram-demo-checks/1.0 (+https://github.com/beaprogram/beaprogram)"


@dataclass
class Check:
    name: str
    url: str
    expect_text: str | None = None
    expect_json: Callable[[object], bool] | None = None
    required: bool = True
    timeout: int = 150


@dataclass
class Result:
    check: Check
    ok: bool
    status: int | None
    seconds: float
    detail: str = ""
    attempts: int = 1
    extra: dict = field(default_factory=dict)


CHECKS = [
    Check("Homebase site", "https://homebase-frontend-54zw.onrender.com/", expect_text="HomeBase"),
    Check("Homebase API health", "https://homebase-backend-blfm.onrender.com/actuator/health",
          expect_json=lambda body: isinstance(body, dict) and body.get("status") == "UP"),
    Check("Homebase listings", "https://homebase-backend-blfm.onrender.com/api/listings?size=1",
          expect_json=lambda body: isinstance(body, dict) and body.get("totalElements", 0) > 0),
    Check("WireCheck sign-in page", "https://wirecheck.onrender.com/login", expect_text="<form"),
    Check("WireCheck test report", "https://beaprogram.github.io/wirecheck-qa/"),
    Check("OceanSight", "https://oceansight-edge.streamlit.app/", required=False),
    Check("Portfolio site", "https://beaprogram.github.io/"),
]


def fetch(url: str, timeout: int) -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read(2_000_000)
    except urllib.error.HTTPError as error:
        return error.code, error.read(200_000)


def evaluate(check: Check, status: int, body: bytes) -> tuple[bool, str]:
    if status != 200:
        return False, f"HTTP {status}"
    if check.expect_text and check.expect_text.encode() not in body:
        return False, f"page does not contain {check.expect_text!r}"
    if check.expect_json:
        try:
            parsed = json.loads(body)
        except ValueError:
            return False, "response is not JSON"
        if not check.expect_json(parsed):
            return False, "unexpected response content"
    return True, "ok"


def run(check: Check, fetcher=fetch, sleep=time.sleep) -> Result:
    started = time.monotonic()
    detail, status = "", None
    for attempt in (1, 2):
        try:
            status, body = fetcher(check.url, check.timeout)
            ok, detail = evaluate(check, status, body)
        except Exception as error:  # timeouts, DNS, TLS: all count as "not answering"
            ok, detail = False, f"{type(error).__name__}: {error}"[:160]
        if ok:
            return Result(check, True, status, time.monotonic() - started, detail, attempt)
        if attempt == 1:
            sleep(20)
    return Result(check, False, status, time.monotonic() - started, detail, 2)


def report(results: list[Result]) -> str:
    lines = ["| Demo | Result | Time | Detail |", "| --- | --- | --- | --- |"]
    for r in results:
        mark = "✅" if r.ok else ("❌" if r.check.required else "⚠️")
        retry = " (after retry)" if r.ok and r.attempts > 1 else ""
        lines.append(f"| [{r.check.name}]({r.check.url}) | {mark} | {r.seconds:.1f}s | {r.detail}{retry} |")
    return "\n".join(lines)


def main() -> int:
    results = [run(c) for c in CHECKS]
    table = report(results)
    print(table)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("## Demo checks\n\n" + table + "\n\n⚠️ marks an optional demo that may be asleep.\n")
    return 1 if any(not r.ok and r.check.required for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
