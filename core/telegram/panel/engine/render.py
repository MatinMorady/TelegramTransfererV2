from core.telegram.panel.menu import (
    main_panel,
    routes_menu,
    sources_menu,
    destinations_menu,
    settings_menu,
    logs_menu,
    admins_menu,
    system_menu
)


from core.telegram.panel.handlers.routes import (
    route_detail_text,
    route_settings_menu_text,
    route_sync_menu_text
)


async def render_panel(
    event,
    session,
    client=None
):

    state = session.get(
        "state",
        "main"
    )


    if state == "main":
        return main_panel()


    if state == "routes":
        return routes_menu()


    if state == "sources":
        return sources_menu()


    if state == "destinations":
        return destinations_menu()


    if state == "settings":
        return settings_menu()


    if state == "logs":
        return logs_menu()


    if state == "admins":
        return admins_menu()


    if state == "system":
        return system_menu()



    if state == "route_settings_menu":

        return route_settings_menu_text()



    if state == "route_sync_settings":

        return route_sync_menu_text()



    if state == "route_manage":

        from core.telegram.panel.handlers.routes import service

        route = service.get_route(
            session.get(
                "route_id"
            )
        )

        if route:

            return route_detail_text(
                route
            )



    if state == "route_edit_select":

        return None



    return None
