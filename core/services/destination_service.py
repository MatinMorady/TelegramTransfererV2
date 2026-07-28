from core.storage.channel_destination import (
    create_destination_channel,
    delete_destination_channel,
    list_destination_channels,
    list_active_destination_channels,
    enable_destination_channel,
    disable_destination_channel
)


def add_destination(
    channel_id,
    name=None,
    transfer_mode="copy",
    delete_message=0,
    delete_database=0,
    delay_seconds=0
):
    return create_destination_channel(
        channel_id,
        name,
        transfer_mode,
        delete_message,
        delete_database,
        delay_seconds
    )


def remove_destination(channel_id):
    return delete_destination_channel(
        channel_id
    )


def get_destinations():
    return list_destination_channels()


def get_active_destinations():
    return list_active_destination_channels()


def enable_destination(channel_id):
    return enable_destination_channel(
        channel_id
    )


def disable_destination(channel_id):
    return disable_destination_channel(
        channel_id
    )
