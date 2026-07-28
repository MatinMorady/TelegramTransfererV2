from core.storage.sqlite_db import get_connection
from datetime import datetime


def init_admins():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS admins (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER UNIQUE NOT NULL,

        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()



def add_admin(user_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT OR IGNORE INTO admins
        (
            user_id,
            created_at
        )
        VALUES (?,?)
        """,
        (
            user_id,
            datetime.now().isoformat()
        )
    )

    conn.commit()
    conn.close()



def remove_admin(user_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM admins
        WHERE user_id=?
        """,
        (user_id,)
    )

    conn.commit()
    conn.close()



def get_admins():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT user_id
        FROM admins
        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()

    return [
        x[0]
        for x in rows
    ]



def is_admin(user_id):

    return user_id in get_admins()
