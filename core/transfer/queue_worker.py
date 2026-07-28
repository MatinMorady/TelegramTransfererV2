import asyncio
import logging
import time

from core.transfer.queue_manager import (
    get_pending,
    set_running,
    complete,
    fail
)

from core.telegram.sender import (
    send_copy,
    send_forward_no_quote
)

from core.storage.transfer_history import save_record
from core.transfer.analyzer import analyze_message
from core.transfer.delete_manager import add_delete_task
from core.storage.advanced_settings import get_auto_delete
from core.storage.logger import write_log, log_exception

from core.system import controller
from core.services.stats_service import stats
from core.routes import service as route_service


logger = logging.getLogger(
    "TelegramTransferer"
)


MAX_ATTEMPTS = 5


class QueueWorker:


    def __init__(
        self,
        client,
        interval=3
    ):

        self.client = client
        self.interval = interval
        self.running = True



    async def start(self):

        logger.info(
            "[QUEUE] WORKER STARTED"
        )


        while self.running:

            try:

                tasks = get_pending(10)

                if tasks:
                    write_log(
                        f"[QUEUE] pending={len(tasks)}",
                        "QUEUE"
                    )


                if not tasks:

                    await asyncio.sleep(
                        self.interval
                    )

                    continue



                for task in tasks:

                    (
                        task_id,
                        route_id,
                        source,
                        destination,
                        message_id,
                        attempts
                    ) = task

                    if attempts >= MAX_ATTEMPTS:

                        logger.error(
                            f"[TASK={task_id}][ROUTE={route_id}] retry limit exceeded"
                        )

                        fail(
                            task_id,
                            "retry limit reached"
                        )

                        continue


                    try:

                        started=time.time()

                        if not set_running(
                            task_id
                        ):
                            continue



                        write_log(
                            f"Getting message source={source} id={message_id}",
                            "QUEUE"
                        )

                        msg = await self.client.get_messages(
                            source,
                            ids=message_id
                        )

                        write_log(
                            f"Message loaded: {bool(msg)}",
                            "QUEUE"
                        )



                        if not msg:

                            complete(
                                task_id
                            )

                            continue




                        write_log(
                            f"Sending message id={msg.id} to {destination}",
                            "QUEUE"
                        )

                        from core.routes import service as route_service

                        route = route_service.get(
                            route_id
                        )

                        mode = "copy"

                        if route:
                            mode = route.get(
                                "settings",
                                {}
                            ).get(
                                "mode",
                                "copy"
                            )


                        write_log(
                            f"Transfer mode: {mode}",
                            "QUEUE"
                        )


                        if mode == "forward":

                            sent = await self.client.forward_messages(
                                destination,
                                msg
                            )

                        elif mode == "copy":

                            sent = await send_forward_no_quote(
                                self.client,
                                destination,
                                msg
                            )

                        elif mode == "reupload":

                            sent = await send_copy(
                                self.client,
                                destination,
                                msg
                            )

                        else:

                            sent = await send_forward_no_quote(
                                self.client,
                                destination,
                                msg
                            )

                        write_log(
                            f"Send result: {bool(sent)}",
                            "QUEUE"
                        )



                        write_log(
                            f"Message sent id={getattr(sent, 'id', None)}",
                            "SUCCESS"
                        )

                        if not sent:

                            fail(
                                task_id,
                                "send failed"
                            )

                            continue



                        info = analyze_message(
                            msg
                        )


                        save_record(
                            source,
                            msg.id,
                            destination,
                            sent.id,
                            info.get(
                                "content_type"
                            ),
                            info.get(
                                "file_size"
                            )
                        )


                        stats.add_transfer()


                        controller.messages_sent += 1

                        controller.last_transfer = str(
                            msg.id
                        )


                        if route_id:

                            route_service.add_stat(
                                route_id,
                                sent=1,
                                last_message=msg.id
                            )



                        auto = get_auto_delete()


                        if auto.get(
                            "enabled",
                            False
                        ):

                            add_delete_task(
                                destination,
                                sent.id,
                                auto.get(
                                    "seconds",
                                    60
                                )
                            )



                        complete(
                            task_id
                        )


                        elapsed=round(
                            time.time()-started,
                            2
                        )

                        write_log(
                            f"Transferred {source} -> {destination} message={msg.id} time={elapsed}s",
                            "SUCCESS"
                        )



                    except Exception as e:

                        log_exception(
                            f"Queue task error task={task_id}: {e}"
                        )

                        fail(
                            task_id,
                            str(e)
                        )



            except Exception as e:

                log_exception(
                    f"Queue worker error: {e}"
                )


            await asyncio.sleep(
                self.interval
            )



    def stop(self):

        self.running = False
