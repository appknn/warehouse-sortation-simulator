def route_parcel(assigned_chute: str, blocked_chutes: set[str]) -> dict[str, str | None]:
    if assigned_chute in blocked_chutes:
        return {
            "destination": "exception_queue",
            "chute_id": None,
        }

    return {
        "destination": "chute",
        "chute_id": assigned_chute,
    }