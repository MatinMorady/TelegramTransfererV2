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

        set_panel_session(
            user_id,
            {
                "menu":"setting_list"
            }
        )

        await event.reply(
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

        await event.reply(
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

        await event.reply(
            "🗑 Send setting key"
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

        await event.reply(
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

        await event.reply(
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

        await event.reply(
            "✅ Setting removed"
        )

        return True



    return False
