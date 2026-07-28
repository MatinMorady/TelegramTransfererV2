from core.telegram.panel.ui import panel_send

from core.telegram.panel.compat.session import (
    set_panel_session
)

from core.services.settings_service import (
    list_settings,
    save_setting,
    remove_setting
)


def settings_text():

    settings = list_settings()

    if not settings:
        return "⚙️ No settings"


    text = "⚙️ Settings List\n\n"

    for key, value in settings.items():

        text += (
            f"• {key} = {value}\n"
        )

    return text



async def handle_settings(
    event,
    user_id,
    session,
    text
):

    if session.get("state") == "panel_delete_delay":

        from core.services.settings_service import save_setting

        try:
            delay = int(text)

            if delay < 0:
                delay = 0

            save_setting(
                "panel_delete_delay",
                delay
            )

            set_panel_session(
                user_id,
                {
                    "menu":"settings",
                    "state":"settings"
                }
            )

            await panel_send(
                event,
                f"✅ Panel auto delete set: {delay}s"
            )

        except Exception:

            await panel_send(
                event,
                "⚠️ Invalid number"
            )

        return True

    if text == "1":

        set_panel_session(
            user_id,
            {
                "menu":"setting_list"
            }
        )

        await panel_send(
            event,
            settings_text()
        )

        return True



    if text == "2":

        set_panel_session(
            user_id,
            {
                "menu":"setting_add_key"
            }
        )

        await panel_send(
            event,
            "⚙️ Send setting key"
        )

        return True



    if text == "3":

        set_panel_session(
            user_id,
            {
                "menu":"setting_delete_key"
            }
        )

        await panel_send(
            event,
            "🗑 Send setting key"
        )

        return True


    if text == "4":

        set_panel_session(
            user_id,
            {
                "menu":"settings",
                "state":"panel_delete_delay"
            }
        )

        await panel_send(
            event,
            "🧹 Send delete delay in seconds\n\n0 = disabled"
        )

        return True


    if session.get("menu") == "panel_delete_delay":

        from core.services.settings_service import save_setting

        try:
            delay = int(text)

            if delay < 0:
                delay = 0

            save_setting(
                "panel_delete_delay",
                delay
            )

            set_panel_session(
                user_id,
                {
                    "menu":"settings"
                }
            )

            await panel_send(
                event,
                f"✅ Panel auto delete set: {delay}s"
            )

        except Exception:

            await panel_send(
                event,
                "⚠️ Invalid number"
            )

        return True



    if session.get("menu") == "setting_add_key":

        set_panel_session(
            user_id,
            {
                "menu":"setting_add_value",
                "key":text
            }
        )

        await panel_send(
            event,
            "✏️ Send value"
        )

        return True



    if session.get("menu") == "setting_add_value":

        key = session.get(
            "key"
        )

        save_setting(
            key,
            text
        )

        set_panel_session(
            user_id,
            {
                "menu":"settings"
            }
        )

        await panel_send(
            event,
            "✅ Setting saved"
        )

        return True



    if session.get("menu") == "setting_delete_key":

        remove_setting(
            text
        )

        set_panel_session(
            user_id,
            {
                "menu":"settings"
            }
        )

        await panel_send(
            event,
            "✅ Setting removed"
        )

        return True



    return False
