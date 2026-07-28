from core.storage.settings import (
    set_setting,
    get_setting,
    delete_setting,
    get_all_settings
)


def save_setting(
    key,
    value
):
    return set_setting(
        key,
        value
    )


def load_setting(
    key,
    default=None
):
    return get_setting(
        key,
        default
    )


def remove_setting(
    key
):
    return delete_setting(
        key
    )


def list_settings():
    return get_all_settings()
