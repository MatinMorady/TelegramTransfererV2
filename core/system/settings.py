from core.storage.settings import (
    get_all_settings,
    set_setting
)


def load_settings():

    return get_all_settings()



def save_settings(data):

    for key,value in data.items():

        set_setting(
            key,
            value
        )
