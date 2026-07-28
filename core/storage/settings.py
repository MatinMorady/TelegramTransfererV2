from core.storage.sqlite_db import get_connection
from datetime import datetime
import json


def set_setting(key, value):

    conn = get_connection()
    cur = conn.cursor()

    if isinstance(value, (dict, list, bool)):
        value = json.dumps(
            value,
            ensure_ascii=False
        )

    cur.execute(
        """
        INSERT INTO settings
        (
            key,
            value,
            updated_at
        )
        VALUES (?,?,?)
        ON CONFLICT(key)
        DO UPDATE SET
        value=excluded.value,
        updated_at=excluded.updated_at
        """,
        (
            key,
            str(value),
            datetime.now().isoformat()
        )
    )

    conn.commit()
    conn.close()



def get_setting(key, default=None):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT value
        FROM settings
        WHERE key=?
        """,
        (key,)
    )

    row = cur.fetchone()

    conn.close()

    if not row:
        return default

    value = row[0]

    try:
        return json.loads(value)

    except:
        return value



def delete_setting(key):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM settings
        WHERE key=?
        """,
        (key,)
    )

    conn.commit()
    conn.close()



def get_all_settings():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT key,value
        FROM settings
        ORDER BY key
        """
    )

    rows = cur.fetchall()

    conn.close()

    result = {}

    for key,value in rows:
        try:
            result[key] = json.loads(value)
        except:
            result[key] = value

    return result
