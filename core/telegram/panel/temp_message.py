import asyncio

from core.services.settings_service import load_setting


async def send_temp_message(client, chat_id, text):

    msg = await client.send_message(
        chat_id,
        text
    )

    try:
        delay = int(
            load_setting(
                "panel_delete_delay",
                0
            )
        )

        if delay > 0:

            async def delete_later():

                await asyncio.sleep(
                    delay
                )

                try:
                    await client.delete_messages(
                        chat_id,
                        msg.id
                    )

                except Exception:
                    pass


            asyncio.create_task(
                delete_later()
            )

    except Exception:
        pass


    return msg.id
