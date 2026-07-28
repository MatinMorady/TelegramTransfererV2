import sqlite3
from pathlib import Path
from datetime import datetime


DB_FILE = Path("data/transferer.db")


def get_connection():

    DB_FILE.parent.mkdir(
        exist_ok=True
    )

    return sqlite3.connect(
        DB_FILE
    )


def init_database():

    conn = get_connection()

    cur = conn.cursor()


    cur.execute("""
    CREATE TABLE IF NOT EXISTS transfers (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        source_channel INTEGER NOT NULL,

        destination_channel INTEGER NOT NULL,

        source_message INTEGER NOT NULL,

        destination_message INTEGER,

        mode TEXT DEFAULT 'forward',

        status TEXT DEFAULT 'success',

        created_at TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS logs (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        level TEXT,

        event TEXT,

        source_channel INTEGER,

        destination_channel INTEGER,

        message_id INTEGER,

        details TEXT,

        created_at TEXT
    )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS delete_queue (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        channel_id INTEGER,

        message_id INTEGER,

        delete_at TEXT,

        status TEXT DEFAULT 'pending'
    )
    """)


    conn.commit()
    conn.close()



def add_transfer(
    source,
    destination,
    source_message,
    destination_message,
    mode="forward"
):

    conn = get_connection()

    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO transfers
        (
        source_channel,
        destination_channel,
        source_message,
        destination_message,
        mode,
        created_at
        )
        VALUES (?,?,?,?,?,?)
        """,
        (
            source,
            destination,
            source_message,
            destination_message,
            mode,
            datetime.now().isoformat()
        )
    )


    conn.commit()
    conn.close()



def add_log(
    event,
    level="INFO",
    source=None,
    destination=None,
    message_id=None,
    details=""
):

    conn = get_connection()

    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO logs
        (
        level,
        event,
        source_channel,
        destination_channel,
        message_id,
        details,
        created_at
        )
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            level,
            event,
            source,
            destination,
            message_id,
            details,
            datetime.now().isoformat()
        )
    )


    conn.commit()
    conn.close()
