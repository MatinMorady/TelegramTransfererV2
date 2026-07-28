from core.telegram.panel.ui import panel_send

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
    if text == "1":

        set_panel_session(
            user_id,
            {
                "menu":"admin_add"
            }
        )

        await panel_send(
            event,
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

        await panel_send(
            event,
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

        await panel_send(
            event,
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

            await panel_send(
            event,
                "✅ Admin added"
            )

        except Exception as e:

            await panel_send(
            event,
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

            await panel_send(
            event,
                "✅ Admin removed"
            )

        except Exception as e:

            await panel_send(
            event,
                f"❌ {e}"
            )

        return True



    return False
