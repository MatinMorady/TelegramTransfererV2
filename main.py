import asyncio
import logging

from core.storage.logger import logger

from telethon import TelegramClient

from config.config import (
    API_ID,
    API_HASH,
    SESSION_NAME
)

from core.system.startup import initialize
from core.system.live_monitor import start_live_checker

from core.telegram.panel.panel import register_panel
from core.telegram.panel.temp_message import send_temp_message

from core.transfer.queue_worker import QueueWorker
from core.transfer.sync_engine import run_sync


# external library log control

logging.getLogger("telethon").setLevel(logging.WARNING)
logging.getLogger("asyncio").setLevel(logging.ERROR)
logging.getLogger("urllib3").setLevel(logging.ERROR)


client = TelegramClient(
    SESSION_NAME,
    API_ID,
    API_HASH,
    connection_retries=20,
    retry_delay=5,
    request_retries=10,
    timeout=60,
    auto_reconnect=True
)


async def main():

    logger.info(
        "🚀 Starting TelegramTransferer V2..."
    )

    initialize()

    

    await client.start()

    logger.info(
        "📱 Telegram client connected"
    )


    queue_worker = QueueWorker(
        client
    )

    asyncio.create_task(
        queue_worker.start()
    )

    from core.routes import service as route_service

    for route in route_service.list_all():

        if route["status"] == "running":

            asyncio.create_task(
                run_sync(
                    client,
                    route["id"]
                )
            )

    logger.info(
        "🔄 Route auto sync started"
    )

    

    start_live_checker(client)
    register_panel(
        client
    )

    logger.info(
        "🎛 Panel system loaded"
    )

    await send_temp_message(
        client,
        "me",
        "🟢 TelegramTransferer V2 آنلاین شد"
    )

    logger.info(
        "✅ TelegramTransferer is running"
    )

    await client.run_until_disconnected()


if __name__ == "__main__":

    with client:

        client.loop.run_until_complete(
            main()
        )
