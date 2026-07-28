from telethon.tl.types import Channel

from core.storage.channel_source import (
    update_source_channel
)

from core.storage.channel_destination import (
    update_destination_channel
)


def normalize_id(channel_id):

    text = str(channel_id)

    if text.startswith("-100"):
        return int(text[4:])

    return int(text)



async def get_channel_name(
    client,
    channel_id
):

    try:

        entity = await client.get_entity(
            channel_id
        )

        if isinstance(entity, Channel):
            return entity.title

        return getattr(
            entity,
            "title",
            None
        )

    except Exception:

        return None



async def resolve_channel_title(
    client,
    channel_id
):

    try:

        entity = await client.get_entity(
            channel_id
        )

        title = (
            getattr(entity, "title", None)
            or getattr(entity, "first_name", None)
            or getattr(entity, "username", None)
        )

        return title or "Unknown"

    except Exception:

        return "Unknown"


async def refresh_route_channels(
    client,
    route
):

    sources = []

    for source in route.get("sources", []):

        title = await resolve_channel_title(
            client,
            source
        )

        sources.append(
            {
                "id": source,
                "title": title
            }
        )


    destinations = []

    for destination in route.get("destinations", []):

        title = await resolve_channel_title(
            client,
            destination
        )

        destinations.append(
            {
                "id": destination,
                "title": title
            }
        )


    route["source_info"] = sources
    route["destination_info"] = destinations

    return route



async def refresh_source(
    client,
    source
):

    name = await get_channel_name(
        client,
        source["channel_id"]
    )


    if name and name != source.get("name"):

        update_source_channel(
            source["channel_id"],
            name=name
        )

        source["name"] = name


    return source




async def refresh_destination(
    client,
    destination
):

    name = await get_channel_name(
        client,
        destination["channel_id"]
    )


    if name and name != destination.get("name"):

        update_destination_channel(
            destination["channel_id"],
            name=name
        )

        destination["name"] = name


    return destination




# سازگاری با main.py قدیمی

async def sync_source_names(
    client
):

    from core.storage.channel_source import (
        list_source_channels
    )


    channels = list_source_channels()


    for channel in channels:

        await refresh_source(
            client,
            channel
        )




async def sync_destination_names(
    client
):

    from core.storage.channel_destination import (
        list_destination_channels
    )


    channels = list_destination_channels()


    for channel in channels:

        await refresh_destination(
            client,
            channel
        )
