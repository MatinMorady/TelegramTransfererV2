from telethon.tl.types import (
    MessageMediaPhoto,
    MessageMediaDocument
)


def analyze_message(msg):

    content_type = "text"
    file_size = None


    if msg.media:

        if isinstance(
            msg.media,
            MessageMediaPhoto
        ):
            content_type = "photo"


        elif isinstance(
            msg.media,
            MessageMediaDocument
        ):

            document = msg.media.document

            if document:

                file_size = getattr(
                    document,
                    "size",
                    None
                )


                mime = getattr(
                    document,
                    "mime_type",
                    ""
                )


                if mime.startswith("video"):
                    content_type = "video"

                elif mime.startswith("audio"):
                    content_type = "audio"

                else:
                    content_type = "document"


    return {
        "content_type": content_type,
        "file_size": file_size
    }
