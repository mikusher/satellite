#!/usr/bin/env python3
"""Check that GitHub can generate a Dependency Graph SBOM.

The asynchronous REST API returns a temporary download URL when ready.
We verify generation, not SBOM contents, and never follow or print that URL.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class GraphUnavailable(Exception):
    pass


def request(url, token):
    req = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2026-03-10",
    })
    try:
        with build_opener(NoRedirect()).open(req, timeout=10) as response:
            return response.status, response.headers, response.read(65536)
    except HTTPError as exc:
        with exc:
            return exc.code, exc.headers, b""
    except (OSError, URLError):
        raise GraphUnavailable("GitHub API transport failed") from None


def verify_graph(repository, token, *, send=request, pause=time.sleep, attempts=12):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise GraphUnavailable("Invalid repository name")
    if not token:
        raise GraphUnavailable("Missing GitHub API token")

    base = f"https://api.github.com/repos/{repository}/dependency-graph/sbom"
    status, _, body = send(f"{base}/generate-report", token)
    if status != 201:
        raise GraphUnavailable(f"SBOM generation request failed (HTTP {status})")

    try:
        payload = json.loads(body)
        report = payload["sbom_url"]
    except (ValueError, KeyError, TypeError):
        raise GraphUnavailable("Invalid SBOM generation response") from None

    # Only authorize the documented same-repository GitHub API report endpoint.
    if not isinstance(report, str) or not re.fullmatch(
        re.escape(base) + r"/fetch-report/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}", report
    ):
        raise GraphUnavailable("Unexpected SBOM report URL")

    for attempt in range(attempts):
        status, headers, _ = send(report, token)
        if status == 302:
            # Do not forward the API token to the signed download URL.
            try:
                location = urlsplit(headers.get("Location", ""))
                valid = (location.scheme == "https" and location.hostname
                         and location.username is None and location.password is None)
            except ValueError:
                valid = False
            if not valid:
                raise GraphUnavailable("Invalid SBOM download redirect")
            return
        if status != 202:
            raise GraphUnavailable(f"SBOM report fetch failed (HTTP {status})")
        if attempt + 1 < attempts:
            pause(5)
    raise GraphUnavailable("Timed out waiting for SBOM generation")


def main():
    try:
        verify_graph(os.environ.get("REPOSITORY", ""), os.environ.get("GH_TOKEN", ""))
    except GraphUnavailable as exc:
        print(f"Dependency Graph not verified: {exc}. Check API access and graph settings.",
              file=sys.stderr)
        return 1
    print("Dependency Graph SBOM generation verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
