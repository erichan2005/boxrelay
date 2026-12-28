

DROP TABLE IF EXISTS events;

CREATE TABLE events (
    event_id text PRIMARY KEY,
    body text NOT NULL,
    status text NOT NULL DEFAULT 'pending',
    next_attempt timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP,
    attempts int NOT NULL DEFAULT 0

);
