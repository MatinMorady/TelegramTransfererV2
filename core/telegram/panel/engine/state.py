import copy

panel_states = {}


def _default_state():
    return {
        "page": "main",
        "state": "main",
        "data": {},
        "meta": {},
        "previous": None,
    }


def get_state(user_id):
    return copy.deepcopy(
        panel_states.get(
            user_id,
            _default_state()
        )
    )


def set_state(
    user_id,
    page,
    data=None,
    meta=None,
    push_history=True
):
    current = get_state(user_id)

    new_data = {
        **current.get("data", {}),
        **(data or {})
    }

    new_meta = {
        **current.get("meta", {}),
        **(meta or {})
    }

    previous = None

    if push_history:
        previous = {
            "page": current.get("page", "main"),
            "state": current.get("state", "main"),
            "data": current.get("data", {})
        }

    panel_states[user_id] = {
        "page": page,
        "state": new_data.get("state", page),
        "data": new_data,
        "meta": new_meta,
        "previous": previous,
    }


def back_state(user_id):
    current = get_state(user_id)

    previous = current.get("previous")

    if not previous:
        return _default_state()

    panel_states[user_id] = {
        "page": previous.get("page", "main"),
        "state": previous.get("state", "main"),
        "data": previous.get("data", {}),
        "meta": {},
        "previous": None,
    }

    return previous


def clear_state(user_id):
    panel_states.pop(
        user_id,
        None
    )
