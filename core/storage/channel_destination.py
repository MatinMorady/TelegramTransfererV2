from core.storage.sqlite_db import get_connection
from datetime import datetime


def create_destination_channel(
    channel_id,
    name=None,
    transfer_mode="copy",
    delete_message=0,
    delete_database=0,
    delay_seconds=0
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO destinations
        (
            channel_id,
            name,
            transfer_mode,
            delete_message,
            delete_database,
            delay_seconds,
            created_at
        )
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            channel_id,
            name,
            transfer_mode,
            delete_message,
            delete_database,
            delay_seconds,
            datetime.now().isoformat()
        )
    )

    conn.commit()
    conn.close()



def delete_destination_channel(channel_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM destinations
        WHERE channel_id=?
        """,
        (
            channel_id,
        )
    )

    conn.commit()
    conn.close()



def list_destination_channels():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        channel_id,
        name,
        enabled,
        transfer_mode,
        delete_message,
        delete_database,
        delay_seconds
        FROM destinations
        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()


    return [
        {
            "channel_id": r[0],
            "name": r[1],
            "enabled": bool(r[2]),
            "transfer_mode": r[3],
            "delete_message": bool(r[4]),
            "delete_database": bool(r[5]),
            "delay_seconds": r[6]
        }
        for r in rows
    ]



def list_active_destination_channels():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        channel_id
        FROM destinations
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



def update_destination_channel(
    channel_id,
    **kwargs
):

    allowed = [
        "name",
        "enabled",
        "transfer_mode",
        "delete_message",
        "delete_database",
        "delay_seconds"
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
        UPDATE destinations
        SET {",".join(fields)}
        WHERE channel_id=?
        """,
        values
    )


    conn.commit()
    conn.close()



def enable_destination_channel(channel_id):

    update_destination_channel(
        channel_id,
        enabled=1
    )



def disable_destination_channel(channel_id):

    update_destination_channel(
        channel_id,
        enabled=0
    )


def get_active_destinations():

    return list_active_destination_channels()
