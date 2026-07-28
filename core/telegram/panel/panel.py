from telethon import events

from core.storage.admin_manager import is_admin

from core.telegram.panel.menu import main_panel
from core.telegram.panel.ui import panel_send
from core.telegram.panel.temp_message import send_temp_message

from core.telegram.panel.compat.session import (
    set_panel_session,
    get_panel_session,
    clear_panel_session,
    back_panel_session
)

from core.telegram.panel.engine.router import dispatch


def register_panel(client):


    @client.on(events.NewMessage(pattern=r"^/panel$"))
    async def panel(event):

        if not event.out:
            return

        if not event.is_private:
            return

        if not is_admin(event.sender_id):
            return


        session = get_panel_session(event.sender_id)

        session["menu"] = "main"

        set_panel_session(
            event.sender_id,
            session
        )


        await panel_send(
            event,
            main_panel()
        )



    @client.on(events.NewMessage())
    async def panel_input(event):

        if not event.out:
            return

        if not event.is_private:
            return

        if not event.text:
            return


        if event.text.startswith("/"):
            return


        user_id = event.sender_id


        session = get_panel_session(
            user_id
        )


        if not session:
            return


        text = event.text.strip().lower()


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

                async def delete_user_message():

                    await asyncio.sleep(
                        delay
                    )

                    try:
                        await event.client.delete_messages(
                            event.chat_id,
                            event.id
                        )

                    except Exception:
                        pass


                asyncio.create_task(
                    delete_user_message()
                )

        except Exception:
            pass


        if text == "c":

            clear_panel_session(
                user_id
            )

            await panel_send(
                event,
                "❌ Panel closed"
            )

            return


        if text == "m":

            set_panel_session(
                user_id,
                {
                    "menu":"main"
                }
            )

            await panel_send(
                event,
                main_panel()
            )

            return
        if text == "b":

            previous = back_panel_session(
                user_id
            )

            print(
                "[BACK ONLY]",
                previous
            )

            session = get_panel_session(
                user_id
            )

            await dispatch(
                event,
                user_id,
                session,
                "__render__",
                client
            )

            return


        try:

            result = await dispatch(
                event,
                user_id,
                session,
                text,
                client
            )


            if result:
                return


            try:
                from core.telegram.panel.temp import send_temp_message

                await send_temp_message(
                    event,
                    "⚠️ Invalid option"
                )
            except Exception:
                pass


        except Exception as e:

            import traceback

            traceback.print_exc()

            try:
                await panel_send(
                    event,
                    f"❌ Panel error: {e}"
                )
            except Exception:
                pass
