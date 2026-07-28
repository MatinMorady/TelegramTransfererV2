import os
import asyncio
from telethon.errors import FloodWaitError
from telethon.tl.types import Message
from core.storage.logger import write_log, log_exception

MAX_CAPTION = 1024

SEND_LOCK = asyncio.Lock()


async def _split_caption(text):

    if not text:
        return "", None

    if len(text) <= MAX_CAPTION:
        return text, None

    return text[:MAX_CAPTION], text


async def send_copy(client, destination, msg: Message):

    try:

        if msg.media:

            write_log(
                "SEND COPY MEDIA:",
                msg.id
            )

            try:

                write_log(
                    "DOWNLOAD START:",
                    msg.id
                )
                path = await asyncio.wait_for(
                    client.download_media(
                        msg,
                        file="./temp_media/"
                    ),
                    timeout=120
                )

                write_log(
                    "DOWNLOAD FINISHED:",
                    path
                )

            except asyncio.TimeoutError:

                write_log(
                    "DOWNLOAD TIMEOUT:",
                    msg.id
                )

                return None


            if path:

                write_log(
                    "DOWNLOADED:",
                    path
                )

                caption, extra = await _split_caption(
                    msg.text or ""
                )

                try:

                    write_log(
                        "UPLOAD START:",
                        msg.id
                    )

                    async with SEND_LOCK:

                        sent = await asyncio.wait_for(
                            client.send_file(
                                destination,
                                path,
                                caption=caption
                            ),
                            timeout=180
                        )

                    write_log(
                        f"Upload done: {bool(sent)}",
                        "SUCCESS"
                    )

                except asyncio.TimeoutError:

                    write_log(
                        "UPLOAD TIMEOUT:",
                        msg.id
                    )

                    return None

                except FloodWaitError as e:

                    write_log(
                        "FLOOD WAIT:",
                        e.seconds
                    )

                    await asyncio.sleep(
                        e.seconds
                    )

                    return None


                if extra:

                    await client.send_message(
                        destination,
                        extra
                    )


                try:
                    os.remove(path)
                except:
                    pass


                return sent


        if msg.text:

            return await client.send_message(
                destination,
                msg.text
            )


        return None


    except Exception as e:

        write_log(
            "SEND COPY ERROR:",
            type(e).__name__,
            e
        )

        return None



async def send_forward_no_quote(client, destination, msg: Message):

    try:

        if msg.media:

            caption, extra = await _split_caption(
                msg.text or ""
            )

            sent = await client.send_file(
                destination,
                msg.media,
                caption=caption
            )

            if extra:

                await client.send_message(
                    destination,
                    extra
                )

            return sent


        if msg.text:

            return await client.send_message(
                destination,
                msg.text
            )


        return None


    except Exception as e:

        write_log(
            "FORWARD ERROR:",
            e
        )

        return None
