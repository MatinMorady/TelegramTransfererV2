from core.storage.settings import (
    get_setting,
    set_setting
)


def get_transfer_mode():
    return get_setting(
        "transfer_mode",
        "copy"
    )


def set_transfer_mode(value):
    set_setting(
        "transfer_mode",
        value
    )


def get_transfer_delay():
    return get_setting(
        "transfer_delay",
        0
    )


def set_transfer_delay(value):
    set_setting(
        "transfer_delay",
        int(value)
    )


# backward compatibility
get_delay = get_transfer_delay
set_delay = set_transfer_delay


def get_caption_mode():
    return get_setting(
        "caption_mode",
        "keep"
    )


def set_caption_mode(value):
    set_setting(
        "caption_mode",
        value
    )


def get_filter_mode():
    return get_setting(
        "filter_mode",
        "all"
    )


def set_filter_mode(value):
    set_setting(
        "filter_mode",
        value
    )


def get_auto_delete():
    return get_setting(
        "auto_delete",
        {
            "enabled": False,
            "seconds": 60
        }
    )


def set_auto_delete(data):
    set_setting(
        "auto_delete",
        data
    )


def get_live_check():
    return get_setting(
        "live_check",
        {
            "enabled": True,
            "interval": 10
        }
    )


def set_live_check(data):
    set_setting(
        "live_check",
        data
    )


def get_scan_limit():
    return get_setting(
        "scan_limit",
        100
    )


def set_scan_limit(value):
    set_setting(
        "scan_limit",
        int(value)
    )


def get_auto_delete_seconds():
    data = get_auto_delete()

    return data.get(
        "seconds",
        60
    )


def set_auto_delete_seconds(value):
    set_auto_delete(
        {
            "enabled": True,
            "seconds": int(value)
        }
    )

