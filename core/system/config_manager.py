from core.storage.settings import (
    get_all_settings,
    get_setting,
    set_setting
)

from core.storage.channel_source import (
    list_active_source_channels
)

from core.services.destination_service import get_active_destinations


def load_config():

    cfg = get_all_settings()

    cfg["sources"] = list_active_source_channels()

    cfg["destinations"] = get_active_destinations()

    return cfg



def save_config(data):

    for key, value in data.items():

        if key in [
            "sources",
            "destinations"
        ]:
            continue

        set_setting(
            key,
            value
        )



def get_value(path, default=None):

    return get_setting(
        path,
        default
    )



def set_value(path, value):

    set_setting(
        path,
        value
    )
