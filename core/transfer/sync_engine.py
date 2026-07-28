import logging
import time

from core.routes.settings_service import get_route_settings
from core.routes import service as route_service
from core.storage.transfer_history import exists_record
from core.transfer.queue_manager import add_task

logger = logging.getLogger("TelegramTransferer")

SYNC_LOCKS = {}


async def run_sync(client, route_id=None):
    requested_route_id = route_id

    if requested_route_id is not None:
        if SYNC_LOCKS.get(requested_route_id):
            logger.info(
                "SYNC skipped already running route=%s",
                requested_route_id
            )
            return

        SYNC_LOCKS[requested_route_id] = True

    start_time = time.time()
    total_checked = 0
    total_added = 0

    try:
        routes = route_service.list_all()

        logger.info(
            "SYNC loaded routes=%s target=%s",
            len(routes),
            requested_route_id
        )

        if requested_route_id is not None:
            routes = [
                r for r in routes
                if r["id"] == requested_route_id
            ]

        logger.info(f"[SYNC] STARTED")

        for route in routes:
            if route["status"] != "running":
                continue

            current_route_id = route["id"]

            settings = get_route_settings(current_route_id)

            if settings["sync_enabled"].lower() not in ("true", "1", "yes", "on"):
                logger.info(
                    "SYNC disabled route=%s",
                    current_route_id
                )
                continue

            limit = int(settings["sync_limit"])

            logger.info(
                f"[ROUTE={current_route_id}] SYNC limit={limit}"
            )

            for source in route["sources"]:
                for destination in route["destinations"]:
                    messages = []

                    source_checked = 0

                    async for msg in client.iter_messages(
                        source,
                        limit=limit
                    ):
                        if msg.action:
                            continue

                        messages.append(msg)
                        source_checked += 1

                    messages.reverse()

                    total_checked += source_checked

                    logger.debug(
                        "SYNC source=%s destination=%s checked=%s",
                        source,
                        destination,
                        source_checked
                    )

                    for msg in messages:
                        if exists_record(
                            source,
                            msg.id,
                            destination
                        ):
                            continue

                        add_task(
                            current_route_id,
                            source,
                            destination,
                            msg.id
                        )

                        total_added += 1

        elapsed = round(
            time.time() - start_time,
            2
        )

        logger.info(
            "SYNC completed checked=%s added=%s time=%ss",
            total_checked,
            total_added,
            elapsed
        )

    finally:
        if requested_route_id is not None:
            SYNC_LOCKS.pop(
                requested_route_id,
                None
            )
