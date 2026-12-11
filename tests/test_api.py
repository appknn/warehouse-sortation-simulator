from uuid import uuid4

import pytest

from app import app


@pytest.mark.parametrize(
    ("blocked_chutes", "expected_outcome"),
    [
        ([], {"destination": "chute", "chute_id": "CHUTE-03"}),
        (["CHUTE-03"], {"destination": "exception_queue", "chute_id": None}),
    ],
)
def test_submit_event_stores_routing_outcome(blocked_chutes, expected_outcome):
    event_id = str(uuid4())

    with app.test_client() as client:
        response = client.post(
            "/events",
            json={
                "event_id": event_id,
                "assigned_chute": "CHUTE-03",
                "blocked_chutes": blocked_chutes,
            },
        )
        retrieved = client.get(f"/events/{event_id}")

    expected = {"event_id": event_id, **expected_outcome}
    assert response.status_code == 201
    assert response.get_json() == expected
    assert retrieved.status_code == 200
    assert retrieved.get_json() == expected


def test_duplicate_event_returns_original_outcome():
    event_id = str(uuid4())
    event = {"event_id": event_id, "assigned_chute": "CHUTE-03"}

    with app.test_client() as client:
        first = client.post("/events", json=event)
        retry = client.post(
            "/events",
            json={**event, "blocked_chutes": ["CHUTE-03"]},
        )
        retrieved = client.get(f"/events/{event_id}")

    assert first.status_code == 201
    assert retry.status_code == 200
    assert retry.get_json() == first.get_json()
    assert retrieved.get_json() == first.get_json()


def test_submit_event_rejects_missing_assigned_chute():
    with app.test_client() as client:
        response = client.post("/events", json={"event_id": "invalid-event"})

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "assigned_chute must be a non-empty string.",
    }


def test_retrieve_missing_event_returns_404():
    with app.test_client() as client:
        response = client.get(f"/events/{uuid4()}")

    assert response.status_code == 404