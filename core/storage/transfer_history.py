from core.storage.sqlite_db import (
    init_database,
    get_connection
)

from datetime import datetime


init_database()


def exists_record(
    source,
    source_message,
    destination
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id
        FROM transfers
        WHERE source_channel=?
        AND source_message=?
        AND destination_channel=?
        """,
        (
            source,
            source_message,
            destination
        )
    )

    result = cur.fetchone()

    conn.close()

    return result is not None



def save_record(
    source,
    source_message,
    destination,
    destination_message,
    content_type=None,
    file_size=None,
    status="success",
    error=None
):

    conn = get_connection()
    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO transfers
        (
        source_channel,
        source_message,
        destination_channel,
        destination_message,
        mode,
        status,
        created_at,
        content_type,
        file_size,
        completed_at,
        error
        )
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """,
        (
        source,
        source_message,
        destination,
        destination_message,
        "forward",
        status,
        datetime.now().isoformat(),
        content_type,
        file_size,
        datetime.now().isoformat(),
        error
        )
    )


    conn.commit()
    conn.close()
