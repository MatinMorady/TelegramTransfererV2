from core.system.controller import (
    start,
    stop,
    status,
    add_stat,
    set_last_transfer
)

from core.system.control import (
    get_mode,
    set_mode
)

from core.system.settings import (
    load_settings,
    save_settings
)

from core.system.config_manager import (
    load_config
)



def start_system():

    return start()



def stop_system():

    return stop()



def system_status():

    return status()



def increase_stat():

    return add_stat()



def update_last_transfer(value):

    return set_last_transfer(
        value
    )



def current_mode():

    return get_mode()



def change_mode(mode):

    return set_mode(
        mode
    )



def get_settings():

    return load_settings()



def update_settings(data):

    return save_settings(
        data
    )



def get_system_config():

    return load_config()
