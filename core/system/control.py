from core.storage.settings import (
    get_setting,
    set_setting
)


def get_mode():

    return get_setting(
        "mode",
        "forward"
    )



def set_mode(mode):

    if mode not in [
        "copy",
        "forward"
    ]:
        return False


    set_setting(
        "mode",
        mode
    )

    return True
