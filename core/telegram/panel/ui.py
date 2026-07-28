from core.telegram.panel.compat.session import (
    get_panel_session,
    set_panel_session,
)

async def panel_send(event, text):
    session = get_panel_session(event.sender_id)

    msg_id = None
    if session:
        msg_id = session.get("panel_message_id")

    if msg_id:
        try:
            await event.client.edit_message(
                event.chat_id,
                msg_id,
                text
            )
            if session is not None:
                session["panel_message_id"] = msg_id
                set_panel_session(
                    event.sender_id,
                    session
                )

            return msg_id
        except Exception as e:
            if "Content of the message was not modified" in str(e):
                return msg_id

            pass

    msg = await event.reply(text)

    is_panel_message = False

    if session is not None:

        old_panel_id = session.get(
            "panel_message_id"
        )

        if old_panel_id:
            is_panel_message = (
                old_panel_id == msg.id
            )

    if session is not None and not session.get("panel_message_id"):

        session["panel_message_id"] = msg.id

        set_panel_session(
            event.sender_id,
            session
        )

        is_panel_message = True


    if not is_panel_message:

        try:
            import asyncio

            from core.services.settings_service import load_setting

            delay = int(
                load_setting(
                    "panel_delete_delay",
                    0
                )
            )

            if delay > 0:

                async def delete_temp():

                    await asyncio.sleep(
                        delay
                    )

                    try:
                        await event.client.delete_messages(
                            event.chat_id,
                            msg.id
                        )

                    except Exception:
                        pass


                asyncio.create_task(
                    delete_temp()
                )

        except Exception:
            pass


    return msg.id
