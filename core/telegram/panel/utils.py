async def entity_title(client, channel_id):

    try:
        entity = await client.get_entity(
            channel_id
        )

        title = (
            getattr(entity, "title", None)
            or getattr(entity, "first_name", None)
            or getattr(entity, "username", None)
        )

        return title or None

    except Exception:
        return None
