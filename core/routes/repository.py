from core.storage.sqlite_db import get_connection
from datetime import datetime


def create_route(name):

    conn = get_connection()
    cur = conn.cursor()

    now = datetime.now().isoformat()

    cur.execute(
        """
        INSERT INTO routes_v2
        (
            name,
            created_at,
            updated_at
        )
        VALUES (?,?,?)
        """,
        (
            name,
            now,
            now
        )
    )

    route_id = cur.lastrowid

    conn.commit()
    conn.close()

    return route_id



def get_route(route_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        id,
        name,
        enabled,
        status
        FROM routes_v2
        WHERE id=?
        """,
        (
            route_id,
        )
    )

    row = cur.fetchone()

    conn.close()

    if not row:
        return None

    return {
        "id": row[0],
        "name": row[1],
        "enabled": row[2],
        "status": row[3],
    }



def get_routes():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
        id,
        name,
        enabled,
        status

        FROM routes_v2

        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows



def update_route(route_id, **kwargs):

    allowed = [
        "name",
        "enabled",
        "status"
    ]

    fields = []
    values = []


    for key,value in kwargs.items():

        if key in allowed:

            fields.append(
                f"{key}=?"
            )

            values.append(value)


    if not fields:
        return


    fields.append(
        "updated_at=?"
    )

    values.append(
        datetime.now().isoformat()
    )


    values.append(route_id)


    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        f"""
        UPDATE routes_v2
        SET {",".join(fields)}
        WHERE id=?
        """,
        values
    )


    conn.commit()
    conn.close()



def delete_route(route_id):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        "DELETE FROM route_sources WHERE route_id=?",
        (route_id,)
    )

    cur.execute(
        "DELETE FROM route_destinations WHERE route_id=?",
        (route_id,)
    )

    cur.execute(
        "DELETE FROM route_settings WHERE route_id=?",
        (route_id,)
    )

    cur.execute(
        "DELETE FROM routes_v2 WHERE id=?",
        (route_id,)
    )

    conn.commit()
    conn.close()



def add_source(route_id, source):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO route_sources
        (
            route_id,
            source_channel
        )
        VALUES (?,?)
        """,
        (
            route_id,
            source
        )
    )

    conn.commit()
    conn.close()



def get_sources(route_id):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        SELECT source_channel
        FROM route_sources
        WHERE route_id=?
        """,
        (route_id,)
    )

    rows=cur.fetchall()

    conn.close()

    return [
        x[0]
        for x in rows
    ]



def add_destination(route_id, destination):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO route_destinations
        (
            route_id,
            destination_channel
        )
        VALUES (?,?)
        """,
        (
            route_id,
            destination
        )
    )

    conn.commit()
    conn.close()




def remove_source(route_id, source):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        DELETE FROM route_sources
        WHERE route_id=?
        AND source_channel=?
        """,
        (
            route_id,
            source
        )
    )

    conn.commit()
    conn.close()



def remove_destination(route_id, destination):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        DELETE FROM route_destinations
        WHERE route_id=?
        AND destination_channel=?
        """,
        (
            route_id,
            destination
        )
    )

    conn.commit()
    conn.close()


def get_destinations(route_id):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        SELECT destination_channel
        FROM route_destinations
        WHERE route_id=?
        """,
        (route_id,)
    )

    rows=cur.fetchall()

    conn.close()

    return [
        x[0]
        for x in rows
    ]



def set_setting(route_id, key, value):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        INSERT INTO route_settings
        (
            route_id,
            key,
            value
        )
        VALUES (?,?,?)

        ON CONFLICT(route_id,key)
        DO UPDATE SET value=excluded.value
        """,
        (
            route_id,
            key,
            str(value)
        )
    )

    conn.commit()
    conn.close()



def get_setting(route_id,key):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        SELECT value
        FROM route_settings
        WHERE route_id=?
        AND key=?
        """,
        (
            route_id,
            key
        )
    )

    row=cur.fetchone()

    conn.close()

    return row[0] if row else None


def get_settings(route_id):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        SELECT key,value
        FROM route_settings
        WHERE route_id=?
        """,
        (
            route_id,
        )
    )

    rows=cur.fetchall()

    conn.close()

    return {
        k:v
        for k,v in rows
    }



def delete_setting(route_id,key):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        DELETE FROM route_settings
        WHERE route_id=?
        AND key=?
        """,
        (
            route_id,
            key
        )
    )

    conn.commit()
    conn.close()



def start_route(route_id):

    update_route(
        route_id,
        status="running",
        enabled=1
    )



def stop_route(route_id):

    update_route(
        route_id,
        status="stopped"
    )



def get_statistics(route_id):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        SELECT
        sent,
        failed,
        skipped,
        deleted,
        last_message,
        last_run
        FROM route_statistics
        WHERE route_id=?
        """,
        (
            route_id,
        )
    )

    row=cur.fetchone()

    conn.close()


    if not row:
        return {
            "sent":0,
            "failed":0,
            "skipped":0,
            "deleted":0,
            "last_message":None,
            "last_run":None
        }


    return {
        "sent":row[0],
        "failed":row[1],
        "skipped":row[2],
        "deleted":row[3],
        "last_message":row[4],
        "last_run":row[5]
    }



def update_statistics(
    route_id,
    sent=0,
    failed=0,
    skipped=0,
    deleted=0,
    last_message=None
):

    conn=get_connection()
    cur=conn.cursor()

    cur.execute(
        """
        INSERT INTO route_statistics
        (
            route_id,
            sent,
            failed,
            skipped,
            deleted,
            last_message,
            last_run
        )
        VALUES (?,?,?,?,?,?,datetime('now'))

        ON CONFLICT(route_id)
        DO UPDATE SET

            sent=sent+excluded.sent,
            failed=failed+excluded.failed,
            skipped=skipped+excluded.skipped,
            deleted=deleted+excluded.deleted,
            last_message=excluded.last_message,
            last_run=datetime('now')

        """,
        (
            route_id,
            sent,
            failed,
            skipped,
            deleted,
            last_message
        )
    )

    conn.commit()
    conn.close()
