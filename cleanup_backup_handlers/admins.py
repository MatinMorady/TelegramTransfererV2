from core.telegram.panel.compat.session import (
    set_panel_session
)

from core.services.admin_service import (
    create_admin,
    delete_admin,
    list_admins
)


def admins_text():

    admins = list_admins()

    if not admins:
        return "👤 No admins"


    text = "👤 Admin List\n\n"

    for i, admin in enumerate(admins, 1):

        text += (
            f"{i}) {admin}\n"
        )

    return text



async def handle_admins(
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
                "menu":"admin_add"
            }
        )

        await event.reply(
            "👤 Send admin user id"
        )

        return True



    if text == "2":

        set_panel_session(
            user_id,
            {
                "menu":"admin_delete"
            }
        )

        await event.reply(
            "🗑 Send admin user id"
        )

        return True



    if text == "3":

        set_panel_session(
            user_id,
            {
                "menu":"admin_list"
            }
        )

        await event.reply(
            admins_text()
        )

        return True



    if session.get("menu") == "admin_add":

        try:

            create_admin(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"admins"
                }
            )

            await event.reply(
                "✅ Admin added"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    if session.get("menu") == "admin_delete":

        try:

            delete_admin(
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"admins"
                }
            )

            await event.reply(
                "✅ Admin removed"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True



    return False
