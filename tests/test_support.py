from __future__ import annotations

import pytest
import requests
import responses

from acme_shop import support

ISSUES_URL = "https://api.github.com/repos/acme/shop/issues"


@pytest.fixture(autouse=True)
def _github_token(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SUPPORT_GITHUB_TOKEN", "test-token-not-a-secret")


@responses.activate
def test_open_ticket_returns_the_issue_number() -> None:
    responses.post(ISSUES_URL, status=201, json={"number": 7, "title": "Refund failed"})

    number = support.open_ticket("acme", "shop", "Refund failed", "Charge ch_123", "octocat")

    assert number == 7


@responses.activate
def test_open_ticket_sends_the_token() -> None:
    responses.post(ISSUES_URL, status=201, json={"number": 7})

    support.open_ticket("acme", "shop", "Refund failed", "Charge ch_123", "octocat")

    sent = responses.calls[0].request
    assert sent.headers["Authorization"] == "Bearer test-token-not-a-secret"


@responses.activate
def test_open_ticket_raises_when_github_refuses() -> None:
    responses.post(ISSUES_URL, status=422, json={"message": "Validation Failed"})

    with pytest.raises(requests.HTTPError):
        support.open_ticket("acme", "shop", "Refund failed", "Charge ch_123", "octocat")
