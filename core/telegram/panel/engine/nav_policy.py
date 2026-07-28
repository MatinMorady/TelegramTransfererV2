# States that should never become Back destinations.

TRANSIENT_STATES = {

    "route_name",
    "route_source",
    "route_destination",

    "route_edit_select",
    "route_delete",
    "route_delete_confirm",

    "route_mode_select",
    "route_add_source",
    "route_remove_source",

    "route_add_destination",
    "route_remove_destination",

    "route_sync_limit",

    "source_add",
    "source_delete",
    "source_toggle",

    "destination_add",
    "destination_delete",
    "destination_toggle",

    "setting_add_key",
    "setting_add_value",
    "setting_delete_key",

    "panel_delete_delay",

    "admin_add",
    "admin_delete",

    "system_mode",
}


STABLE_STATES = {

    "main",

    "sources",
    "destinations",

    "routes",
    "route_settings_menu",
    "route_sync_menu",

    "settings",
    "logs",
    "admins",
    "system",
}


BACK_SKIP_STATES = TRANSIENT_STATES
