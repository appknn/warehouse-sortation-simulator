from flask import Flask, jsonify, request

from database import get_outcome, save_outcome
from simulator import route_parcel

app = Flask(__name__)


@app.post("/events")
def submit_event():
    event = request.get_json(silent=True)

    if not isinstance(event, dict):
        return jsonify(error="Expected a JSON object."), 400

    event_id = event.get("event_id")
    assigned_chute = event.get("assigned_chute")
    blocked_chutes = event.get("blocked_chutes", [])

    if not isinstance(event_id, str) or not event_id.strip() or "/" in event_id:
        return jsonify(error="event_id must be a non-empty string without slashes."), 400

    if not isinstance(assigned_chute, str) or not assigned_chute.strip():
        return jsonify(error="assigned_chute must be a non-empty string."), 400

    if not isinstance(blocked_chutes, list) or any(
        not isinstance(chute, str) or not chute.strip()
        for chute in blocked_chutes
    ):
        return jsonify(error="blocked_chutes must be a list of non-empty strings."), 400

    outcome = route_parcel(assigned_chute, set(blocked_chutes))
    stored_outcome, created = save_outcome(event_id, outcome)

    return jsonify(stored_outcome), 201 if created else 200


@app.get("/events/<event_id>")
def retrieve_event(event_id):
    outcome = get_outcome(event_id)

    if outcome is None:
        return jsonify(error="Event not found."), 404

    return jsonify(outcome)