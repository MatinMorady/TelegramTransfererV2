from core.storage.advanced_settings import (
    get_transfer_mode,
    get_transfer_delay,
    get_auto_delete,
    get_filter_mode,
    get_caption_mode
)


def get_transfer_settings():

    auto_delete = get_auto_delete()

    return {
        "mode": get_transfer_mode(),

        "delay": get_transfer_delay(),

        "auto_delete": auto_delete.get(
            "enabled",
            False
        ),

        "auto_delete_seconds": auto_delete.get(
            "seconds",
            60
        ),

        "filter": get_filter_mode(),

        "caption": get_caption_mode()
    }
