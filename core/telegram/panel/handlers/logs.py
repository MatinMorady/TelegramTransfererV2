from core.telegram.panel.ui import panel_send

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
    if text == "1":

        await panel_send(
            event,
            logs_text()
        )

        return True



    if text == "2":

        count = transfer_statistics()

        await panel_send(
            event,
            f"📊 Total Transfers: {count}"
        )

        return True



    if text == "3":

        await panel_send(
            event,
            "🗑 Clear logs coming soon"
        )

        return True



    return False
