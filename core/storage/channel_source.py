from core.storage.sqlite_db import get_connection
from datetime import datetime


def create_source_channel(
    channel_id,
    name=None,
    enabled=1
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS sources (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            channel_id INTEGER UNIQUE NOT NULL,

            name TEXT,

            enabled INTEGER DEFAULT 1,

            created_at TEXT
        )
        """
    )


    cur.execute(
        """
        INSERT OR IGNORE INTO sources
        (
            channel_id,
            name,
            enabled,
            created_at
        )
        VALUES (?,?,?,?)
        """,
        (
            channel_id,
            name,
            enabled,
            datetime.now().isoformat()
        )
    )


    conn.commit()
    conn.close()



def delete_source_channel(channel_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM sources
        WHERE channel_id=?
        """,
        (channel_id,)
    )

    conn.commit()
    conn.close()



def list_source_channels():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        channel_id,
        name,
        enabled

        FROM sources

        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()


    return [
        {
            "channel_id": r[0],
            "name": r[1],
            "enabled": bool(r[2])
        }
        for r in rows
    ]



def list_active_source_channels():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT channel_id
        FROM sources
        WHERE enabled=1
        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()


    return [
        x[0]
        for x in rows
    ]


def update_source_channel(
    channel_id,
    **kwargs
):

    allowed = [
        "name",
        "enabled"
    ]

    fields = []
    values = []


    for key, value in kwargs.items():

        if key in allowed:

            fields.append(
                f"{key}=?"
            )

            values.append(value)


    if not fields:
        return


    values.append(channel_id)


    conn = get_connection()
    cur = conn.cursor()


    cur.execute(
        f"""
        UPDATE sources
        SET {",".join(fields)}
        WHERE channel_id=?
        """,
        values
    )


    conn.commit()
    conn.close()



def enable_source_channel(channel_id):

    update_source_channel(
        channel_id,
        enabled=1
    )



def disable_source_channel(channel_id):

    update_source_channel(
        channel_id,
        enabled=0
    )
