CREATE TABLE IF NOT EXISTS routing_outcomes (
    event_id TEXT PRIMARY KEY,
    destination TEXT NOT NULL,
    chute_id TEXT
);