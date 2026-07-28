from core.storage.channel_source import (
    create_source_channel,
    delete_source_channel,
    list_source_channels,
    list_active_source_channels,
    enable_source_channel,
    disable_source_channel
)


def add_channel(channel_id, name=None):
    return create_source_channel(
        channel_id,
        name
    )


def remove_channel(channel_id):
    return delete_source_channel(
        channel_id
    )


def get_channels():
    return list_source_channels()


def get_active_channels():
    return list_active_source_channels()


def enable_channel(channel_id):
    return enable_source_channel(
        channel_id
    )


def disable_channel(channel_id):
    return disable_source_channel(
        channel_id
    )
