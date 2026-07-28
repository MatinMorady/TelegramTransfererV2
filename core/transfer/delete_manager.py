from datetime import datetime, timedelta

from core.storage.sqlite_db import get_connection


def add_delete_task(
    channel_id,
    message_id,
    seconds
):

    delete_time = (
        datetime.now()
        + timedelta(seconds=seconds)
    ).isoformat()


    conn = get_connection()
    cur = conn.cursor()


    cur.execute(
        """
        INSERT INTO delete_queue
        (
            channel_id,
            message_id,
            delete_at
        )
        VALUES (?,?,?)
        """,
        (
            channel_id,
            message_id,
            delete_time
        )
    )


    conn.commit()
    conn.close()



def get_pending_deletes():

    conn = get_connection()
    cur = conn.cursor()


    cur.execute(
        """
        SELECT
        id,
        channel_id,
        message_id,
        delete_at

        FROM delete_queue

        WHERE status='pending'
        """
    )


    rows = cur.fetchall()

    conn.close()


    return rows



def mark_deleted(task_id):

    conn = get_connection()
    cur = conn.cursor()


    cur.execute(
        """
        UPDATE delete_queue
        SET status='completed'
        WHERE id=?
        """,
        (
            task_id,
        )
    )


    conn.commit()
    conn.close()
