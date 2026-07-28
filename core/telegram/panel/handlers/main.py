from core.telegram.panel.ui import panel_send

from core.telegram.panel.compat.session import (
    set_panel_session,
    clear_panel_session
)

from core.telegram.panel.menu import (
    main_panel,
    sources_menu,
    destinations_menu,
    routes_menu,
    settings_menu,
    logs_menu,
    admins_menu,
    system_menu
)


async def handle_main(
    event,
    user_id,
    session,
    text
):

    if text == "0":

        clear_panel_session(
            user_id
        )

        await panel_send(
            event,
            "❌ Panel closed"
        )

        return True


    menus = {

        "1": ("sources", sources_menu),

        "2": ("destinations", destinations_menu),

        "3": ("routes", routes_menu),

        "4": ("settings", settings_menu),

        "5": ("logs", logs_menu),

        "6": ("admins", admins_menu),

        "7": ("system", system_menu)

    }


    if text in menus:

        name, func = menus[text]


        set_panel_session(
            user_id,
            {
                "menu": name,
                "state": name,
                "panel_message_id": session.get("panel_message_id")
            }
        )


        await panel_send(
            event,
            func()
        )

        return True


    return False
