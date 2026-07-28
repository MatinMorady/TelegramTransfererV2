from core.storage.sqlite_db import get_connection


def migrate_route_v2():

    conn = get_connection()
    cur = conn.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS routes_v2 (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT UNIQUE,

        enabled INTEGER DEFAULT 1,

        status TEXT DEFAULT 'stopped',

        created_at TEXT,

        updated_at TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_sources (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        route_id INTEGER NOT NULL,

        source_channel INTEGER NOT NULL,

        UNIQUE(route_id, source_channel)
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_destinations (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        route_id INTEGER NOT NULL,

        destination_channel INTEGER NOT NULL,

        UNIQUE(route_id, destination_channel)
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_settings_global (

        key TEXT PRIMARY KEY,

        value TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_settings (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        route_id INTEGER NOT NULL,

        key TEXT NOT NULL,

        value TEXT,

        UNIQUE(route_id,key)
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_runs (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        route_id INTEGER NOT NULL,

        status TEXT,

        started_at TEXT,

        stopped_at TEXT,

        error TEXT,

        retry_count INTEGER DEFAULT 0
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS route_statistics (

        route_id INTEGER PRIMARY KEY,

        sent INTEGER DEFAULT 0,

        failed INTEGER DEFAULT 0,

        skipped INTEGER DEFAULT 0,

        deleted INTEGER DEFAULT 0,

        last_message INTEGER,

        last_run TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS transfer_queue (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        route_id INTEGER NOT NULL,

        source_channel INTEGER,

        destination_channel INTEGER,

        message_id INTEGER,

        status TEXT DEFAULT 'pending',

        attempts INTEGER DEFAULT 0,

        last_error TEXT,

        created_at TEXT
    )
    """)


    conn.commit()
    conn.close()


if __name__ == "__main__":

    migrate_route_v2()

    print("Route V2 migration completed")
