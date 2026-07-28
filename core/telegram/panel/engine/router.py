from core.telegram.panel.handlers.main import (
    handle_main
)

from core.telegram.panel.handlers.routes import (
    handle_routes
)

from core.telegram.panel.handlers.sources import (
    handle_sources
)

from core.telegram.panel.handlers.destinations import (
    handle_destinations
)

from core.telegram.panel.handlers.settings import (
    handle_settings
)

from core.telegram.panel.handlers.logs import (
    handle_logs
)

from core.telegram.panel.handlers.admins import (
    handle_admins
)

from core.telegram.panel.handlers.system import (
    handle_system
)


HANDLERS = {

    "main": handle_main,

    "routes": handle_routes,

    "sources": handle_sources,

    "destinations": handle_destinations,

    "settings": handle_settings,

    "logs": handle_logs,

    "admins": handle_admins,

    "system": handle_system

}


STATE_HANDLERS = {

    "source_add": handle_sources,
    "source_delete": handle_sources,
    "source_toggle": handle_sources,

    "destination_add": handle_destinations,
    "destination_delete": handle_destinations,
    "destination_toggle": handle_destinations,

    "route_name": handle_routes,
    "route_source": handle_routes,
    "route_destination": handle_routes,
    "route_delete": handle_routes,
    "route_delete_confirm": handle_routes,
    "route_edit_select": handle_routes,

    "route_manage_select": handle_routes,
    "route_manage": handle_routes,
    "route_sources": handle_routes,
    "route_destinations": handle_routes,
    "route_rename": handle_routes,
    "route_add_source": handle_routes,
    "route_remove_source": handle_routes,
    "route_add_destination": handle_routes,
    "route_remove_destination": handle_routes,
    "route_sync_settings": handle_routes,
    "route_mode_select": handle_routes,
    "route_settings_menu": handle_routes,
    
    "setting_add_key": handle_settings,
    "setting_add_value": handle_settings,
    "setting_delete_key": handle_settings,
    "setting_list": handle_settings,
    "panel_delete_delay": handle_settings,

    "admin_add": handle_admins,
    "admin_delete": handle_admins,
    "admin_list": handle_admins,

    "system_mode": handle_system

}


async def dispatch(
    event,
    user_id,
    session,
    text,
    client=None
):

    if text == "__render__":

        from core.telegram.panel.engine.render import render_panel
        from core.telegram.panel.ui import panel_send

        result = await render_panel(
            event,
            session,
            client
        )

        if result:

            await panel_send(
                event,
                result
            )

        return True


    menu = session.get(
        "menu",
        "main"
    )

    internal_state = session.get(
        "state"
    )


    handler = None


    if internal_state:

        handler = STATE_HANDLERS.get(
            internal_state
        )


    if not handler:

        handler = HANDLERS.get(
            menu
        )


    if not handler:

        return False


    try:

        return await handler(
            event,
            user_id,
            session,
            text,
            client
        )


    except TypeError:

        return await handler(
            event,
            user_id,
            session,
            text
        )
