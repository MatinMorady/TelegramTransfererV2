from core.telegram.panel.compat.session import (
    set_panel_session
)

from core.services.system_service import (
    start_system,
    stop_system,
    system_status,
    current_mode,
    change_mode,
    get_settings
)


def system_text():

    status = system_status()
    mode = current_mode()

    return (
        "🖥 System Status\n\n"
        f"Status: {status}\n"
        f"Mode: {mode}"
    )



async def handle_system(
    event,
    user_id,
    session,
    text
):

    if text == "0":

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



    if text == "1":

        await event.reply(
            system_text()
        )

        return True



    if text == "2":

        try:

            start_system()

            await event.reply(
                "✅ System started"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    if text == "3":

        try:

            stop_system()

            await event.reply(
                "⛔ System stopped"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    if text == "4":

        set_panel_session(
            user_id,
            {
                "menu":"system_mode"
            }
        )

        await event.reply(
            "⚙️ Send mode\n\n"
            "forward\n"
            "copy\n"
            "mirror"
        )

        return True



    if session.get("menu") == "system_mode":

        try:

            change_mode(
                text
            )

            set_panel_session(
                user_id,
                {
                    "menu":"system"
                }
            )

            await event.reply(
                "✅ Mode updated"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    return False
