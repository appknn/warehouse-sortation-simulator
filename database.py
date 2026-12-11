import os

import psycopg
from psycopg.rows import dict_row


def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)


def save_outcome(event_id, outcome):
    with connect() as connection:
        inserted = connection.execute(
            """
            INSERT INTO routing_outcomes (event_id, destination, chute_id)
            VALUES (%s, %s, %s)
            ON CONFLICT (event_id) DO NOTHING
            RETURNING event_id, destination, chute_id
            """,
            (event_id, outcome["destination"], outcome["chute_id"]),
        ).fetchone()

        if inserted is not None:
            return inserted, True

        existing = connection.execute(
            """
            SELECT event_id, destination, chute_id
            FROM routing_outcomes
            WHERE event_id = %s
            """,
            (event_id,),
        ).fetchone()

        return existing, False


def get_outcome(event_id):
    with connect() as connection:
        return connection.execute(
            """
            SELECT event_id, destination, chute_id
            FROM routing_outcomes
            WHERE event_id = %s
            """,
            (event_id,),
        ).fetchone()