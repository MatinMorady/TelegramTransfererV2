from core.transfer.transfer import start_transfer


async def run_transfer(client):
    return await start_transfer(
        client
    )
