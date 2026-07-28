import asyncio
from datetime import datetime

from core.transfer.delete_manager import (
    get_pending_deletes,
    mark_deleted
)

from core.storage.logger import write_log, log_exception


async def delete_worker(client):

    while True:

        tasks = get_pending_deletes()

        now = datetime.now()

        for task in tasks:

            task_id = task[0]
            channel_id = task[1]
            message_id = task[2]
            delete_at = datetime.fromisoformat(task[3])

            if delete_at <= now:

                try:

                    await client.delete_messages(
                        channel_id,
                        message_id
                    )

                    mark_deleted(task_id)

                    write_log(
                        "Deleted:",
                        channel_id,
                        message_id
                    )


                except Exception as e:

                    write_log(
                        "DELETE ERROR:",
                        e
                    )


        await asyncio.sleep(10)