import pytest

from app import app


@pytest.mark.parametrize(
    ("blocked_chutes", "expected_outcome"),
    [
        ([], {"destination": "chute", "chute_id": "CHUTE-03"}),
        (["CHUTE-03"], {"destination": "exception_queue", "chute_id": None}),
    ],
)
def test_submit_event_returns_routing_outcome(blocked_chutes, expected_outcome):
    with app.test_client() as client:
        response = client.post(
            "/events",
            json={
                "assigned_chute": "CHUTE-03",
                "blocked_chutes": blocked_chutes,
            },
        )

    assert response.status_code == 200
    assert response.get_json() == expected_outcome


def test_submit_event_rejects_missing_assigned_chute():
    with app.test_client() as client:
        response = client.post("/events", json={"blocked_chutes": []})

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "assigned_chute must be a non-empty string.",
    }