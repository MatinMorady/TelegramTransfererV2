from core.telegram.panel.ui import panel_send

from core.telegram.panel.compat.session import set_panel_session

from core.services.channel_service import (
    add_channel,
    remove_channel,
    get_channels,
    enable_channel,
    disable_channel
)

from core.services.channel_sync import refresh_source


async def sources_text(client):

    channels = get_channels()

    if not channels:
        return "📥 No sources"

    for c in channels:
        await refresh_source(
            client,
            c
        )

    text = "📥 Source List\n\n"

    for i,c in enumerate(channels,1):

        status = "🟢" if c["enabled"] else "🔴"

        text += (
            f"{i}) {status} {c.get('name') or 'Unknown'}\n"
            f"   ID: `{c['channel_id']}`\n\n"
        )

    return text



async def handle_sources(
    event,
    user_id,
    session,
    text,
    client=None
):

    menu = session.get(
        "menu"
    )
    if menu == "source_add":

        try:

            add_channel(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"sources"
                }
            )

            await panel_send(
                event,
                "✅ Source added"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if menu == "source_delete":

        try:

            remove_channel(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"sources"
                }
            )

            await panel_send(
                event,
                "🗑 Source removed"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if menu == "source_toggle":

        try:

            channel_id=int(text)

            channels=get_channels()

            item=None

            for c in channels:
                if c["channel_id"]==channel_id:
                    item=c
                    break


            if not item:
                raise Exception("Source not found")


            if item["enabled"]:
                disable_channel(channel_id)
                msg="🔴 Disabled"

            else:
                enable_channel(channel_id)
                msg="🟢 Enabled"


            await panel_send(
                event,
                msg
            )


        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if text=="1":

        set_panel_session(
            user_id,
            {
                "menu":"source_add"
            }
        )

        await panel_send(
            event,
            "📥 Send source id"
        )

        return True



    if text=="2":

        set_panel_session(
            user_id,
            {
                "menu":"source_delete"
            }
        )

        await panel_send(
            event,
            "🗑 Send source id"
        )

        return True



    if text=="3":

        await panel_send(
            event,
            await sources_text(client)
        )

        return True



    if text=="4":

        set_panel_session(
            user_id,
            {
                "menu":"source_toggle"
            }
        )

        await panel_send(
            event,
            "🔄 Send source id to toggle"
        )

        return True



    return False
