from pathlib import Path

p = Path("core/telegram/panel/navigation.py")

p.write_text("""
from core.telegram.panel.session import (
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


MENU_MAP = {

    "main": main_panel,

    "sources": sources_menu,

    "destinations": destinations_menu,

    "routes": routes_menu,

    "settings": settings_menu,

    "logs": logs_menu,

    "admins": admins_menu,

    "system": system_menu
}


PARENT_MAP = {

    "sources": "main",
    "destinations": "main",
    "routes": "main",
    "settings": "main",
    "logs": "main",
    "admins": "main",
    "system": "main",

    # sources children
    "source_add": "sources",
    "source_delete": "sources",

    # destinations children
    "destination_add": "destinations",
    "destination_delete": "destinations",

    # routes children
    "route_add": "routes",
    "route_delete": "routes",

}


async def navigation_handler(
    event,
    user_id,
    session,
    text
):

    key = text.lower()


    if key == "c":

        clear_panel_session(
            user_id
        )

        await event.reply(
            "❌ Panel closed"
        )

        return True



    if key == "m":

        set_panel_session(
            user_id,
            {
                "menu":"main"
            }
        )

        await event.reply(
            main_panel()
        )

        return True



    if key == "b":

        current = session.get(
            "menu",
            "main"
        )


        parent = PARENT_MAP.get(
            current
        )


        if parent:

            set_panel_session(
                user_id,
                {
                    "menu":parent
                }
            )


            await event.reply(
                MENU_MAP[parent]()
            )

        else:

            await event.reply(
                main_panel()
            )


        return True


    return False
""")

print("navigation fixed")
