"""Support tickets, opened as GitHub issues. The token comes from the environment."""

from __future__ import annotations

import os

import requests

TIMEOUT_SECONDS = 10.0


def open_ticket(owner: str, repo: str, title: str, body: str, assignee: str) -> int:
    """Open an issue for the teammate who looks into the problem, and return its number."""
    response = requests.post(
        f"https://api.github.com/repos/{owner}/{repo}/issues",
        json={"title": title, "body": body, "assignee": assignee},
        headers={
            "Authorization": f"Bearer {os.environ['SUPPORT_GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
        },
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return response.json()["number"]
