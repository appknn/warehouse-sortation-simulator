from simulator import route_parcel


def test_routes_parcel_to_assigned_chute():
    outcome = route_parcel("CHUTE-03", {"CHUTE-02"})

    assert outcome == {
        "destination": "chute",
        "chute_id": "CHUTE-03",
    }


def test_routes_parcel_to_exception_queue_when_assigned_chute_is_blocked():
    outcome = route_parcel("CHUTE-03", {"CHUTE-03"})

    assert outcome == {
        "destination": "exception_queue",
        "chute_id": None,
    }