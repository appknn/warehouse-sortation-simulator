# Warehouse Sortation Simulator

A Python simulator that routes parcels to their assigned warehouse chutes.
If a parcel's assigned chute is blocked, the simulator sends it to the
exception queue.

## Run the tests

With a Python virtual environment active, run:

```bash
python -m pip install -r requirements.txt
python -m pytest
```