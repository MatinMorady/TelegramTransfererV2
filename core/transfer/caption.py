from core.storage.advanced_settings import get_caption_mode


def process_caption(message):

    mode = get_caption_mode()


    if mode == "remove":
        return None


    return getattr(
        message,
        "message",
        None
    )
