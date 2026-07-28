def check_filter(msg, filter_type):

    if not filter_type:
        return True


    if filter_type == "all":
        return True


    has_media = bool(msg.media)


    if filter_type == "text":

        return not has_media


    if filter_type == "photo":

        if not has_media:
            return False

        return msg.photo is not None


    if filter_type == "video":

        if not has_media:
            return False

        if msg.document:

            mime = getattr(
                msg.document,
                "mime_type",
                ""
            )

            return mime.startswith("video")


        return False


    if filter_type == "audio":

        if not has_media:
            return False

        if msg.document:

            mime = getattr(
                msg.document,
                "mime_type",
                ""
            )

            return mime.startswith("audio")


        return False


    if filter_type == "document":

        if not has_media:
            return False

        return msg.document is not None


    return True
