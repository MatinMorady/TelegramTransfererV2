from core.storage.sqlite_db import get_connection
from datetime import datetime


def add_task(
    route_id,
    source,
    destination,
    message_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id
        FROM transfers
        WHERE
            source_channel=?
            AND destination_channel=?
            AND source_message=?
            AND status='success'
        LIMIT 1
        """,
        (
            source,
            destination,
            message_id
        )
    )

    if cur.fetchone():
        conn.close()
        return False


    cur.execute(
        """
        SELECT id
        FROM transfer_queue
        WHERE
            route_id=?
            AND source_channel=?
            AND destination_channel=?
            AND message_id=?
            AND status IN ('pending','processing')
        LIMIT 1
        """,
        (
            route_id,
            source,
            destination,
            message_id
        )
    )

    if cur.fetchone():
        conn.close()
        return False

    cur.execute(
        """
        INSERT INTO transfer_queue
        (
            route_id,
            source_channel,
            destination_channel,
            message_id,
            status,
            attempts,
            created_at
        )
        VALUES (?,?,?,?,?,?,?)
        """,
        (
            route_id,
            source,
            destination,
            message_id,
            "pending",
            0,
            datetime.now().isoformat()
        )
    )

    conn.commit()
    conn.close()



def get_pending(limit=10):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        id,
        route_id,
        source_channel,
        destination_channel,
        message_id,
        attempts

        FROM transfer_queue

        WHERE status='pending'

        ORDER BY id

        LIMIT ?
        """,
        (
            limit,
        )
    )

    rows = cur.fetchall()

    conn.close()

    return rows



def set_running(task_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE transfer_queue

        SET status='running'

        WHERE id=?
        AND status='pending'
        """,
        (
            task_id,
        )
    )

    changed = cur.rowcount

    conn.commit()
    conn.close()

    return changed == 1



def complete(task_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE transfer_queue

        SET status='done'

        WHERE id=?
        """,
        (
            task_id,
        )
    )

    conn.commit()
    conn.close()



def fail(task_id, error):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT attempts
        FROM transfer_queue
        WHERE id=?
        """,
        (
            task_id,
        )
    )

    row = cur.fetchone()

    attempts = 0

    if row:
        attempts = row[0]


    if attempts + 1 >= 5:

        cur.execute(
            """
            UPDATE transfer_queue

            SET
            status='failed',
            attempts=attempts+1,
            last_error=?

            WHERE id=?
            """,
            (
                str(error),
                task_id
            )
        )

    else:

        cur.execute(
            """
            UPDATE transfer_queue

            SET
            status='pending',
            attempts=attempts+1,
            last_error=?

            WHERE id=?
            """,
            (
                str(error),
                task_id
            )
        )


    conn.commit()
    conn.close()
