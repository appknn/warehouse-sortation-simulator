# Warehouse Sortation Simulator

A Python simulator that routes parcels to their assigned warehouse chutes.
If a parcel's assigned chute is blocked, the simulator sends it to the
exception queue.

## Run the tests

Start Docker Desktop. From the project root with a Python virtual environment
active, run:

```bash
python -m pip install -r requirements.txt
docker compose up -d db
docker compose exec db psql -U sortation -d sortation -c '\d routing_outcomes'
export DATABASE_URL='postgresql://sortation:sortation@127.0.0.1:5433/sortation'
python -m pytest
```

If PostgreSQL is still starting, rerun the table check before running pytest.