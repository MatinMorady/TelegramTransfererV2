from pathlib import Path

p = Path("core/telegram/panel/session.py")

p.write_text("""
panel_sessions = {}


def set_panel_session(user_id, data):

    current = panel_sessions.get(
        user_id
    )

    history = []

    if current:
        history = current.get(
            "history",
            []
        )


    new_menu = data.get(
        "menu",
        "main"
    )


    if current:

        old_menu = current.get(
            "menu"
        )

        if old_menu and old_menu != new_menu:

            history.append(
                old_menu
            )


    panel_sessions[user_id] = {
        "menu": new_menu,
        "history": history
    }



def get_panel_session(user_id):

    return panel_sessions.get(
        user_id
    )



def back_panel_session(user_id):

    session = panel_sessions.get(
        user_id
    )


    if not session:

        return "main"


    history = session.get(
        "history",
        []
    )


    if history:

        menu = history.pop()

        panel_sessions[user_id] = {
            "menu": menu,
            "history": history
        }

        return menu


    return "main"



def clear_panel_session(user_id):

    if user_id in panel_sessions:

        del panel_sessions[user_id]
""")



p = Path("core/telegram/panel/navigation.py")

text = p.read_text()


text = text.replace(
"""from core.telegram.panel.session import (
    set_panel_session,
    clear_panel_session
)""",
"""from core.telegram.panel.session import (
    set_panel_session,
    clear_panel_session,
    back_panel_session
)"""
)


old = """        current = session.get(
            "menu",
            "main"
        )


        parent = PARENT_MAP.get(
            current
        )


        if parent:

            set_panel_session(
                user_id,
                {
                    "menu":parent
                }
            )


            await event.reply(
                MENU_MAP[parent]()
            )

        else:

            await event.reply(
                main_panel()
            )
"""


new = """        menu = back_panel_session(
            user_id
        )


        await event.reply(
            MENU_MAP.get(
                menu,
                main_panel
            )()
        )
"""


text = text.replace(
    old,
    new
)


p.write_text(text)

print("back navigation fixed")
