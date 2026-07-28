from core.services.channel_service import (
    add_channel,
    remove_channel,
    get_channels
)

from core.services.destination_service import (
    add_destination,
    remove_destination,
    get_destinations
)



def create_source_channel_channel(channel):

    return add_channel(
        channel,
        str(channel)
    )



def delete_source_channel_channel(channel):

    return remove_channel(
        channel
    )



def add_destination_channel(channel):

    return add_destination(
        channel,
        str(channel)
    )



def remove_destination_channel(channel):

    return remove_destination(
        channel
    )



def get_source_channels():

    return [
        x["channel_id"]
        for x in get_channels()
    ]



def get_destination_channels():

    return [
        x["channel_id"]
        for x in get_destinations()
    ]
