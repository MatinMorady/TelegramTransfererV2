from core.telegram.panel.compat.session import (
    set_panel_session
)

from core.services.log_service import (
    list_logs,
    transfer_statistics
)


def logs_text():

    logs = list_logs()

    if not logs:
        return "📜 No logs"


    text = "📜 Recent Logs\n\n"

    for i, log in enumerate(logs, 1):

        text += (
            f"{i}) {log}\n"
        )

    return text



async def handle_logs(
    event,
    user_id,
    session,
    text
):

    if text == "0":

        set_panel_session(
            user_id,
            {
                "menu":"main"
            }
        )

        await event.reply(
            "🤖 Telegram Transferer"
        )

        return True



    if text == "1":

        await event.reply(
            logs_text()
        )

        return True



    if text == "2":

        count = transfer_statistics()

        await event.reply(
            f"📊 Total Transfers: {count}"
        )

        return True



    if text == "3":

        await event.reply(
            "🗑 Clear logs coming soon"
        )

        return True



    return False
