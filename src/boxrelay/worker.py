import time

import httpx
import psycopg

from boxrelay.retry import next_delay

DATABASE_URL = "postgresql://boxrelay:boxrelay@127.0.0.1:5432/boxrelay"
RECEIVER_URL = "http://127.0.0.1:9000/webhook"
MAX_ATTEMPTS = 5


def record_failure(conn, event_id):
    with conn.transaction():
        row = conn.execute(
            "UPDATE events SET attempts = attempts + 1 WHERE event_id = %s RETURNING attempts",
            (event_id,),
        ).fetchone()
        attempts = row[0]
        if attempts >= MAX_ATTEMPTS:
            conn.execute("UPDATE events SET status = 'dead' WHERE event_id = %s", (event_id,))
        else:
            delay = next_delay(attempts)
            conn.execute(
                "UPDATE events SET next_attempt = now() + make_interval(secs => %s) "
                "WHERE event_id = %s",
                (delay, event_id),
            )


def replay(conn, event_id):
    conn.execute(
        "UPDATE events SET status = 'pending', next_attempt = now(), attempts = 0 "
        "WHERE event_id = %s AND status = 'dead'",
        (event_id,),
    )


def show(conn, event_id):
    attempts, status, wait = conn.execute(
        "SELECT attempts, status, round(extract(epoch FROM next_attempt - now())) "
        "FROM events WHERE event_id = %s",
        (event_id,),
    ).fetchone()
    print(event_id, "| attempts:", attempts, "| status:", status, "| next try in", wait, "seconds")


def deliver(event_id, body):
    try:
        response = httpx.post(RECEIVER_URL, json={"event_id": event_id, "body": body}, timeout=2)
    except httpx.HTTPError:
        return False
    print("  ", event_id, "got status code", response.status_code)
    return 200 <= response.status_code <= 299


def record_success(conn, event_id):
    conn.execute("UPDATE events SET status = 'delivered' WHERE event_id = %s", (event_id,))


def run_once(conn):
    with conn.transaction():
        rows = conn.execute(
            "SELECT event_id, body FROM events WHERE status = 'pending' "
            "AND next_attempt <= now() FOR UPDATE SKIP LOCKED"
        ).fetchall()
        for event_id, body in rows:
            if deliver(event_id, body):
                record_success(conn, event_id)
            else:
                record_failure(conn, event_id)
            show(conn, event_id)


if __name__ == "__main__":
    with psycopg.connect(DATABASE_URL, autocommit=True) as conn:
        conn.execute("DELETE FROM events")
        conn.execute("INSERT INTO events (event_id, body) VALUES ('evt-1', 'Pikachu moved')")
        conn.execute("INSERT INTO events (event_id, body) VALUES ('evt-2', 'Eevee moved')")
        conn.execute("INSERT INTO events (event_id, body) VALUES ('evt-3', 'Snorlax moved')")
        for number in range(1, 9):
            print("--- pass", number, "---")
            run_once(conn)
            time.sleep(1)
