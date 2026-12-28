import sys

import psycopg

DATABASE_URL = "postgresql://boxrelay:boxrelay@127.0.0.1:5432/boxrelay"
CRASH = "crash" in sys.argv


def is_new(conn, event_id):
    result = conn.execute(
        "INSERT INTO seen_events (event_id) VALUES (%s) ON CONFLICT DO NOTHING",
        (event_id,),
    )
    return result.rowcount == 1


def handle(conn, event_id, pokemon):
    with conn.transaction():
        if not is_new(conn, event_id):
            return "duplicate event"
        if CRASH and pokemon == "Eevee":
            raise RuntimeError("simulated crash")
        conn.execute("INSERT INTO box (pokemon) VALUES (%s)", (pokemon,))
        return "handled"


if __name__ == "__main__":
    with psycopg.connect(DATABASE_URL, autocommit=True) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS seen_events (event_id text PRIMARY KEY)")
        conn.execute("CREATE TABLE IF NOT EXISTS box (pokemon text)")
        print(handle(conn, "evt-1", "Pikachu"))
        print(handle(conn, "evt-2", "Eevee"))
        print(handle(conn, "evt-1", "Pikachu"))
        print("box contains:", conn.execute("SELECT pokemon FROM box").fetchall())
