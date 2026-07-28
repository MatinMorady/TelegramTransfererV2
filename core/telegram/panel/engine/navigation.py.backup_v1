from core.telegram.panel.compat.session import (
    back_panel_session,
    get_panel_session
)


async def go_back(
    event,
    user_id,
    client,
    dispatch
):

    previous = back_panel_session(
        user_id
    )


    session = get_panel_session(
        user_id
    )


    session["menu"] = previous.get(
        "page",
        "main"
    )

    session["state"] = previous.get(
        "state",
        "main"
    )


    session.update(
        previous.get(
            "data",
            {}
        )
    )


    await dispatch(
        event,
        user_id,
        session,
        "__render__",
        client
    )


    return True
