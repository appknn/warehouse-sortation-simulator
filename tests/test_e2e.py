import json
import os
from urllib.request import Request, urlopen
from uuid import uuid4

import pytest


BASE_URL = os.getenv("E2E_BASE_URL")

pytestmark = pytest.mark.skipif(
    not BASE_URL,
    reason="Set E2E_BASE_URL to test a running API.",
)


def call_api(path, payload=None):
    if payload is None:
        request = Request(f"{BASE_URL}{path}")
    else:
        request = Request(
            f"{BASE_URL}{path}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

    with urlopen(request, timeout=5) as response:
        return response.status, json.load(response)


@pytest.mark.parametrize(
    ("blocked_chutes", "expected_destination", "expected_chute"),
    [
        ([], "chute", "CHUTE-03"),
        (["CHUTE-03"], "exception_queue", None),
    ],
)
def test_routing_and_retry_over_http(
    blocked_chutes, expected_destination, expected_chute
):
    event_id = str(uuid4())
    event = {
        "event_id": event_id,
        "assigned_chute": "CHUTE-03",
        "blocked_chutes": blocked_chutes,
    }
    expected = {
        "event_id": event_id,
        "destination": expected_destination,
        "chute_id": expected_chute,
    }

    assert call_api("/events", event) == (201, expected)

    retry = {
        **event,
        "blocked_chutes": [] if blocked_chutes else ["CHUTE-03"],
    }
    assert call_api("/events", retry) == (200, expected)
    assert call_api(f"/events/{event_id}") == (200, expected)