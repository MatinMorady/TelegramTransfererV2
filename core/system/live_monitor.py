from telethon import events
from pathlib import Path

from core.storage.sqlite_db import get_connection
from core.transfer.queue_manager import add_task
from core.storage.logger import write_log, log_exception


def start_live_checker(client):



    @client.on(events.NewMessage())
    async def handler(event):


        try:

            source = event.chat_id

            if not source:
                return




            conn = get_connection()
            cur = conn.cursor()


            cur.execute(
                """
                SELECT
                r.id,
                rd.destination_channel

                FROM routes_v2 r

                JOIN route_sources rs
                ON r.id = rs.route_id

                JOIN route_destinations rd
                ON r.id = rd.route_id

                WHERE rs.source_channel=?
                AND r.status='running'
                """,
                (
                    source,
                )
            )


            routes = cur.fetchall()


            conn.close()


            if not routes:
                return


            for route_id, destination in routes:

                write_log(
                    f"LIVE task added route={route_id} msg={event.id}",
                    "DEBUG"
                )

                add_task(
                    route_id,
                    source,
                    destination,
                    event.id
                )


        except Exception as e:

            write_log(
                f"Live error: {e}",
                "ERROR"
            )