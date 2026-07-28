from core.telegram.panel.engine import state


META_KEYS = {
    "panel_message_id",
}


def set_panel_session(
    user_id,
    data
):
    old = state.get_state(user_id)

    menu = data.get(
        "menu",
        old.get("page", "main")
    )

    internal_state = data.get(
        "state",
        menu
    )

    clean_data = {
        **old.get("data", {}),
        **{
            k: v
            for k, v in data.items()
            if k not in META_KEYS and k != "menu"
        }
    }

    clean_meta = {
        **old.get("meta", {}),
        **{
            k: v
            for k, v in data.items()
            if k in META_KEYS
        }
    }

    clean_data["state"] = internal_state

    state.set_state(
        user_id,
        menu,
        clean_data,
        meta=clean_meta
    )


def get_panel_session(
    user_id
):
    current = state.get_state(user_id)

    result = {
        "menu": current.get("page", "main"),
        "state": current.get("state", "main"),
    }

    result.update(
        current.get("data", {})
    )

    result.update(
        current.get("meta", {})
    )

    result["menu"] = current.get("page", "main")
    result["state"] = current.get("state", "main")

    return result


def back_panel_session(
    user_id
):
    return state.back_state(user_id)


def clear_panel_session(
    user_id
):
    state.clear_state(user_id)
