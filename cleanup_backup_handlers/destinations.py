from core.telegram.panel.compat.session import set_panel_session

from core.services.destination_service import (
    add_destination,
    remove_destination,
    get_destinations,
    enable_destination,
    disable_destination
)

from core.services.channel_sync import refresh_destination


async def destinations_text(client):

    destinations = get_destinations()

    if not destinations:
        return "📤 No destinations"

    for d in destinations:
        await refresh_destination(
            client,
            d
        )

    text = "📤 Destination List\n\n"

    for i, d in enumerate(destinations,1):

        status = "🟢" if d["enabled"] else "🔴"

        text += (
            f"{i}) {status} {d.get('name') or 'Unknown'}\n"
            f"   ID: `{d['channel_id']}`\n"
            f"   Mode: {d['transfer_mode']}\n"
            f"   Delay: {d['delay_seconds']}s\n\n"
        )

    return text



async def handle_destinations(
    event,
    user_id,
    session,
    text,
    client=None
):

    menu=session.get("menu")


    if text=="0":

        set_panel_session(
            user_id,
            {
                "menu":"main"
            }
        )

        await event.reply(
            "🤖 Telegram Transferer"
        )

        return True



    if menu=="destination_add":

        try:

            add_destination(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"destinations"
                }
            )

            await event.reply(
                "✅ Destination added"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    if menu=="destination_delete":

        try:

            remove_destination(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"destinations"
                }
            )

            await event.reply(
                "🗑 Destination removed"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    if menu=="destination_toggle":

        try:

            channel_id=int(text)

            item=None

            for d in get_destinations():

                if d["channel_id"]==channel_id:
                    item=d
                    break


            if not item:
                raise Exception("Destination not found")


            if item["enabled"]:

                disable_destination(channel_id)

                msg="🔴 Disabled"

            else:

                enable_destination(channel_id)

                msg="🟢 Enabled"


            await event.reply(msg)


        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )


        return True



    if text=="1":

        set_panel_session(
            user_id,
            {
                "menu":"destination_add"
            }
        )

        await event.reply(
            "📤 Send destination id"
        )

        return True



    if text=="2":

        set_panel_session(
            user_id,
            {
                "menu":"destination_delete"
            }
        )

        await event.reply(
            "🗑 Send destination id"
        )

        return True



    if text=="3":

        set_panel_session(
            user_id,
            {
                "menu":"destination_toggle"
            }
        )

        await event.reply(
            "🔄 Send destination id to toggle"
        )

        return True



    if text=="4":

        await event.reply(
            await destinations_text(
                client
            )
        )

        return True


    return False
