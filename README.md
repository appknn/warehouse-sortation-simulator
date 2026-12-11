# Warehouse Sortation Simulator

A Python simulator that routes parcels to their assigned warehouse chutes.
If a parcel's assigned chute is blocked, the simulator sends it to the
exception queue.

## Run the simulator

Start Docker Desktop and run this from the project root:

```bash
docker compose up --build --wait
```

The API is available at `http://127.0.0.1:8000`. Submit a parcel event with:

```bash
curl -i http://127.0.0.1:8000/events \
  -H 'Content-Type: application/json' \
  -d '{"event_id":"demo-1","assigned_chute":"CHUTE-03","blocked_chutes":[]}'
```

Retrieve the stored outcome with `GET /events/demo-1`. Reusing `demo-1`
returns the previously stored outcome. Use a new ID to try a new routing decision.

## Run the tests

With the Compose stack running and a Python virtual environment active:

```bash
python -m pip install -r requirements.txt
export DATABASE_URL='postgresql://sortation:sortation@127.0.0.1:5433/sortation'
export E2E_BASE_URL='http://127.0.0.1:8000'
python -m pytest -q
```

Stop the stack with `docker compose down`. The database volume persists
between runs.