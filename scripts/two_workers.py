import psycopg

DATABASE_URL = "postgresql://boxrelay:boxrelay@127.0.0.1:5432/boxrelay"


def claim(conn):
    row = conn.execute(
        "SELECT event_id FROM events "
        "WHERE status = 'pending' AND next_attempt <= now() "
        "ORDER BY event_id LIMIT 1 FOR UPDATE SKIP LOCKED"
    ).fetchone()
    return row[0]


if __name__ == "__main__":
    conn_a = psycopg.connect(DATABASE_URL, autocommit=True)
    conn_b = psycopg.connect(DATABASE_URL, autocommit=True)
    conn_a.execute("DELETE FROM events")
    conn_a.execute("INSERT INTO events (event_id, body) VALUES ('evt-1', 'Pikachu moved')")
    conn_a.execute("INSERT INTO events (event_id, body) VALUES ('evt-2', 'Eevee moved')")
    conn_a.execute("INSERT INTO events (event_id, body) VALUES ('evt-3', 'Snorlax moved')")
    conn_a.execute("BEGIN")
    print("worker A claimed", claim(conn_a))
    conn_a.close()
    print("worker A crashed")
    with conn_b.transaction():
        print("worker B claimed", claim(conn_b))
    conn_b.close()
