from core.routes.repository import (
    set_setting,
    get_setting
)


DEFAULTS = {
    "mode": "copy",
    "delay": "0",
    "filter": "all",
    "auto_delete": "false",
    "caption": "keep",
    "sync_enabled": "true",
    "sync_limit": "1000"
}


def get_route_settings(route_id):

    result = {}

    for key, default in DEFAULTS.items():

        value = get_setting(
            route_id,
            key
        )

        if value is None:
            value = default

        result[key] = value

    return result



def set_route_setting(
    route_id,
    key,
    value
):

    return set_setting(
        route_id,
        key,
        value
    )
