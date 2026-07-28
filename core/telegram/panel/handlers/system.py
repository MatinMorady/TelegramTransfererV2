from core.telegram.panel.ui import panel_send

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
    if text == "1":

        await panel_send(
            event,
            system_text()
        )

        return True



    if text == "2":

        try:

            start_system()

            await panel_send(
            event,
                "✅ System started"
            )

        except Exception as e:

            await panel_send(
            event,
                f"❌ {e}"
            )

        return True



    if text == "3":

        try:

            stop_system()

            await panel_send(
            event,
                "⛔ System stopped"
            )

        except Exception as e:

            await panel_send(
            event,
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

        await panel_send(
            event,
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

            await panel_send(
            event,
                "✅ Mode updated"
            )

        except Exception as e:

            await panel_send(
            event,
                f"❌ {e}"
            )

        return True



    return False
