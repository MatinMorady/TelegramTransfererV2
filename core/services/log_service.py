from core.storage.logger import (
    write_log,
    get_logs,
    get_transfer_count
)


def add_log(message):

    return write_log(
        message
    )


def list_logs(limit=20):

    return get_logs(
        limit
    )


def transfer_statistics():

    return get_transfer_count()
