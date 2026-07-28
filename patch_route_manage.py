from pathlib import Path
import shutil
from datetime import datetime


def backup(path):
    p = Path(path)
    if p.exists():
        b = p.with_suffix(
            p.suffix + ".backup_" + datetime.now().strftime("%Y%m%d_%H%M%S")
        )
        shutil.copy2(p,b)
        print("backup:", b)


# backup files
for f in [
    "core/telegram/panel/handlers/routes.py",
    "core/telegram/panel/engine/router.py",
]:
    backup(f)


# router states
p = Path("core/telegram/panel/engine/router.py")
s = p.read_text()

if '"route_manage_select"' not in s:
    s = s.replace(
        '"route_edit_select": handle_routes,',
        '''"route_edit_select": handle_routes,

    "route_manage_select": handle_routes,
    "route_manage": handle_routes,
    "route_rename": handle_routes,
    "route_add_source": handle_routes,
    "route_remove_source": handle_routes,
    "route_add_destination": handle_routes,
    "route_remove_destination": handle_routes,''',
        1
    )

p.write_text(s)


# imports routes handler
p = Path("core/telegram/panel/handlers/routes.py")
s = p.read_text()

if "update_route" not in s:
    s = s.replace(
'''from core.routes.settings_service import (
    get_route_settings,
    set_route_setting
)''',
'''from core.routes.settings_service import (
    get_route_settings,
    set_route_setting
)

from core.routes.repository import (
    update_route
)''',
1
)


# add route manage block
if 'if menu == "route_manage":' not in s:

    marker = "    # Main route menu options"

    block = r'''
    if menu == "route_manage":

        route_id = session.get("route_id")

        if not route_id:
            return True


        if text == "1":

            service.start(route_id)

            await event.reply(
                "🟢 Route started"
            )

            return True


        if text == "2":

            service.stop(route_id)

            await event.reply(
                "🔴 Route stopped"
            )

            return True


        if text == "3":

            set_panel_session(
                user_id,
                {
                    "menu":"route_rename",
                    "route_id":route_id
                }
            )

            await event.reply(
                "✏️ Send new name"
            )

            return True


        if text == "4":

            set_panel_session(
                user_id,
                {
                    "menu":"route_add_source",
                    "route_id":route_id
                }
            )

            await event.reply(
                "📥 Send source ID"
            )

            return True


        if text == "5":

            set_panel_session(
                user_id,
                {
                    "menu":"route_add_destination",
                    "route_id":route_id
                }
            )

            await event.reply(
                "📤 Send destination ID"
            )

            return True

'''

    s = s.replace(marker, block + marker, 1)


p.write_text(s)

print("DONE")
