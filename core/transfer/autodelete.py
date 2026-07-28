import asyncio
from core.storage.logger import write_log, log_exception


async def delete_after(message, seconds):

    try:

        await asyncio.sleep(seconds)

        await message.delete()

    except Exception as e:

        write_log(
            "AUTO DELETE ERROR:",
            e
        )