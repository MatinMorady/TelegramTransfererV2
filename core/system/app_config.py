from core.storage.settings import (
    get_setting,
    set_setting
)

from core.storage.channel_source import (
    list_active_source_channels
)

from core.storage.channel_destination import (
    get_active_destinations
)



def list_source_channels():

    return list_active_source_channels()



def get_destinations():

    return get_active_destinations()



def get_mode():

    return get_setting(
        "mode",
        "forward"
    )



def get_auto_delete():

    return get_setting(
        "auto_delete",
        {
            "enabled": False,
            "seconds": 60
        }
    )



def set_mode(value):

    set_setting(
        "mode",
        value
    )



def set_auto_delete(value):

    set_setting(
        "auto_delete",
        value
    )
