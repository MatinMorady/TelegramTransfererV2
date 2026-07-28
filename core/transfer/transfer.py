import asyncio
import logging

from telethon import TelegramClient

logger = logging.getLogger('TelegramTransferer')

from core.system.settings import load_settings

from core.storage.transfer_history import save_record, exists_record
from core.services.destination_service import get_destinations
from core.routes.provider import get_routes_for_source
from core.services.channel_service import get_active_channels
from core.transfer.analyzer import analyze_message
from core.transfer.transfer_settings import get_transfer_settings
from core.transfer.filter_manager import check_filter
from core.transfer.delete_manager import add_delete_task
from core.telegram.sender import send_copy
from core.transfer.queue_manager import add_task
from core.system import controller
from core.services.stats_service import stats
from core.routes import service as route_service


async def start_transfer(client: TelegramClient):

    settings = load_settings()

    sources = get_active_channels()
    destinations = get_destinations()
    limit = settings.get("check_limit", 10)
    transfer_settings = get_transfer_settings()

    mode = transfer_settings["mode"]

    route_delay = transfer_settings["delay"]


    if not sources:
        logger.warning("No source configured")
        return


    logger.info("TRANSFER started")


    for source in sources:

        logger.debug(
            "Source loaded: %s",
            source
        )

        messages = []


        async for msg in client.iter_messages(
            source,
            limit=limit
        ):

            if msg.action:
                continue

            messages.append(msg)


        messages.reverse()


        routes = get_routes_for_source(source)

        if not routes:
            logger.warning(
                "No routes for source: %s",
                source
            )
            continue


        for route in routes:


            if route.get("route_id"):

                route_info = route_service.get(
                    route["route_id"]
                )

                if not route_info:
                    continue

                if route_info["status"] != "running":
                    logger.warning(
                        "Route stopped: %s",
                        route["route_id"]
                    )
                    continue



            destination = route["destination"]
            route_mode = route["mode"]
            route_delay = route["delay"]
            route_filter = route["filter"]
            route_auto_delete = route["auto_delete"]

            if route_auto_delete is None:

                auto = get_auto_delete()

                route_auto_delete = auto.get(
                    "enabled",
                    False
                )

                if route_auto_delete:

                    route_delay = auto.get(
                        "seconds",
                        60
                    )


            if route_delay is None:
                route_delay = get_transfer_delay()


            logger.debug(
                "ROUTE active source=%s destination=%s",
                source,
                destination
            )


            for msg in messages:


                if route.get("route_id"):

                    route_info = route_service.get(
                        route["route_id"]
                    )

                    if not route_info:
                        break

                    if route_info["status"] != "running":
                        logger.warning(
                            "Transfer interrupted by route stop: %s",
                            route["route_id"]
                        )
                        break



                if not check_filter(
                    msg,
                    route_filter
                ):
                    continue


                if exists_record(
                    source,
                    msg.id,
                    destination
                ):
                    continue


                try:


                    add_task(
                        route.get("route_id"),
                        source,
                        destination,
                        msg.id
                    )

                    sent = True


                except Exception as e:

                    stats.add_error()


                    if route.get("route_id"):

                        route_service.add_stat(
                            route["route_id"],
                            failed=1
                        )


                    logger.error(
                        "Transfer error: %s",
                        e
                    )

                    


    logger.info("TRANSFER completed")
