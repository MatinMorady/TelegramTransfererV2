import asyncio
from core.transfer.sync_engine import run_sync
from core.telegram.panel.ui import *
from core.storage.logger import write_log

from core.telegram.panel.compat.session import set_panel_session
from core.telegram.panel.utils import entity_title
from core.routes import service
from core.routes.settings_service import (
    get_route_settings,
    set_route_setting
)

from core.routes.repository import (
    update_route
)


from core.services.channel_sync import (
    refresh_route_channels
)


async def routes_text(client=None):

    routes = service.list_all()

    if not routes:
        return "🔀 No routes"


    text = "🔀 Transfer Routes\n\n"


    for i, r in enumerate(routes, 1):

        if client:
            r = await refresh_route_channels(
                client,
                r
            )


        status = "🟢" if r["enabled"] else "🔴"


        text += (
            f"{i}) {status} {r['name']}\n\n"
        )


        text += "📥 Sources:\n"


        if r.get("source_info"):

            for item in r["source_info"]:

                text += (
                    f"   ├ {item['title']}\n"
                    f"   │  ID: `{item['id']}`\n"
                )

        else:

            text += "   └ None\n"


        text += "\n📤 Destinations:\n"


        if r.get("destination_info"):

            for item in r["destination_info"]:

                text += (
                    f"   └ {item['title']}\n"
                    f"      ID: `{item['id']}`\n"
                )

        else:

            text += "   └ None\n"


        text += "\n"


    return text




def route_settings_text(route_id):

    settings = get_route_settings(
        route_id
    )

    text = "⚙️ Route Settings\n\n"

    for k,v in settings.items():

        if k == "mode":
            mode_name = {
                "reupload": "📤 Re-upload Media",
                "copy": "📋 Copy Message",
                "forward": "↪️ Forward Message"
            }.get(
                str(v),
                str(v)
            )

            text += (
                f"{k}: {mode_name}\n"
            )

        else:

            text += (
                f"{k}: `{v}`\n"
            )

    return text



def route_sync_menu_text():

    return (
        "🔄 Route Sync\\n\\n"
        "1) ▶️ Sync Now\\n"
        "2) ⚙️ Sync Settings\\n"
        "3) 📊 Sync Status\\n"
        "0) ⬅️ Back"
    )


def route_settings_menu_text():

    return (
        "⚙️ Route Settings\n\n"
        "1) Transfer Mode\n"
        "2) Delay\n"
        "3) Filter\n"
        "4) Caption\n"
        "5) Auto Delete\n"
        "0) ⬅️ Back"
    )


def route_detail_text(route):

    stats = route.get(
        "statistics",
        {}
    )

    return (
        "🔀 Route Details\n\n"
        f"ID: {route['id']}\n"
        f"Name: {route['name']}\n"
        f"Status: {route['status']}\n"
        f"Enabled: {route['enabled']}\n\n"

        "📥 Sources:\n"
        + "\n".join(
            str(x)
            for x in route.get("sources",[])
        )
        +
        "\n\n📤 Destinations:\n"
        +
        "\n".join(
            str(x)
            for x in route.get("destinations",[])
        )
        +
        "\n\n📊 Statistics:\n"
        f"Sent: {stats.get('sent',0)}\n"
        f"Failed: {stats.get('failed',0)}\n"
        f"Skipped: {stats.get('skipped',0)}\n"
        f"Deleted: {stats.get('deleted',0)}"
    )



def get_route_by_index(index):

    routes = service.list_all()

    if index < 1 or index > len(routes):
        return None

    return routes[index - 1]




async def handle_routes(
    event,
    user_id,
    session,
    text,
    client=None
):

    write_log(
        f"[PANEL] STATE: TEXT={text} MENU={session.get('menu')} STATE={session.get('state')} DATA={session}",
        "DEBUG"
    )

    write_log(
        f"[PANEL] SESSION: {session}",
        "DEBUG"
    )

    menu = session.get(
        "menu"
    )

    state = session.get(
        "state"
    )


    # Navigation render mode
    if text == "__render__":

        if state == "routes":

            await panel_send(
                event,
                await routes_text(client)
            )

            return True


        if state == "route_settings_menu":

            await panel_send(
                event,
                route_settings_menu_text()
            )

            return True


        if state == "route_sync_menu":

            await panel_send(
                event,
                route_sync_menu_text()
            )

            return True


        if state == "route_manage":

            route = service.get_route(
                session.get("route_id")
            )

            if route:

                await panel_send(
                    event,
                    route_detail_text(route)
                )

                return True




    # Internal states first

    if state == "route_name":

        route = service.create(text)

        set_panel_session(
            user_id,
            {
                **session,
                "menu": "routes",
                "state": "route_source",
                "route_id": route
            }
        )

        await panel_send(
            event,
            "📥 Send source id"
        )

        return True



    if state == "route_source":

        try:

            service.add_route_source(
                session["route_id"],
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu": "routes",
                "state": "route_destination",
                    "route_id": session["route_id"]
                }
            )

            await panel_send(
                event,
                "📤 Send destination id"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_destination":

        try:

            service.add_route_destination(
                session["route_id"],
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu": "routes"
                }
            )

            await panel_send(
                event,
                "✅ Route created"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_settings_menu":

        if text == "0":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":session.get("route_id")
                }
            )

            await panel_send(
                event,
                "⬅️ Back to Route"
            )

            return True


        if text == "1":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_mode_select",
                    "route_id":session.get("route_id")
                }
            )

            await panel_send(
                event,
                "⚙️ Transfer Mode\n\n"
                "1) 🧹 Clean\n"
                "2) 📋 Copy\n"
                "3) ↪️ Forward"
            )

            return True





        if text == "6":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_settings",
                    "route_id":session.get("route_id")
                }
            )

            settings = get_route_settings(
                session.get("route_id")
            )

            status = settings.get(
                "sync_enabled",
                "true"
            )

            limit = settings.get(
                "sync_limit",
                "1000"
            )

            await panel_send(
                event,
                "⚙️ Sync Settings\n\n"
                f"Status: {status}\n"
                f"Limit: {limit}\n\n"
                "1) Enable Sync\n"
                "2) Disable Sync\n"
                "3) Change Limit\n"
                "0) Back"
            )

            return True


        await panel_send(
            event,
            "⏳ This setting will be added next."
        )

        return True



    if state == "route_mode_select":

        route_id = session.get("route_id")

        modes = {
            "1": "reupload",
            "2": "copy",
            "3": "forward"
        }

        if text not in modes:

            await panel_send(
                event,
                "❌ Invalid mode"
            )

            return True


        set_route_setting(
            route_id,
            "mode",
            modes[text]
        )


        set_panel_session(
            user_id,
            {
                "menu":"routes",
                "state":"route_manage",
                "route_id":route_id
            }
        )


        await panel_send(
            event,
            f"✅ Mode changed to: {modes[text]}"
        )

        return True


    if state == "route_delete":

        try:

            route = get_route_by_index(
                int(text)
            )

            if not route:

                await panel_send(
                    event,
                    "❌ Invalid route number"
                )

                return True


            set_panel_session(
                user_id,
                {
                    "menu": "routes",
                "state": "route_delete_confirm",
                    "route_id": route["id"]
                }
            )


            await panel_send(
                event,
                "⚠️ Type CONFIRM to delete."
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_delete_confirm":

        if text != "CONFIRM":

            set_panel_session(
                user_id,
                {
                    "menu": "routes"
                }
            )

            await panel_send(
                event,
                "❌ Delete cancelled"
            )

            return True


        try:

            service.remove(
                session["route_id"]
            )


            set_panel_session(
                user_id,
                {
                    "menu": "routes"
                }
            )


            await panel_send(
                event,
                "✅ Route deleted"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_edit_select":

        if not text or not text.isdigit():

            await panel_send(
                event,
                "❌ Invalid route selection"
            )

            return True


        try:

            route = get_route_by_index(
                int(text)
            )

            if not route:
                await panel_send(
                    event,
                    "❌ Invalid route"
                )
                return True


            set_panel_session(
                user_id,
                {
                    "menu": "routes",
                "state": "route_manage",
                    "route_id": route["id"]
                }
            )


            if client:
                route = await refresh_route_channels(
                    client,
                    route
                )


            msg = (
                f"🔀 Manage Route\n\n"
                f"📌 Name: {route['name']}\n"
                f"📊 Status: {route['status']}\n\n"
            )


            msg += "📥 Sources:\n"

            if route.get("source_info"):

                for item in route["source_info"]:

                    msg += (
                        f"├ {item['title']}\n"
                        f"│ ID: `{item['id']}`\n"
                    )

            else:

                msg += "└ None\n"


            msg += "\n📤 Destinations:\n"

            if route.get("destination_info"):

                for item in route["destination_info"]:

                    msg += (
                        f"└ {item['title']}\n"
                        f"  ID: `{item['id']}`\n"
                    )

            else:

                msg += "└ None\n"


            stats = route.get("statistics", {})

            msg += (
                "\n📈 Statistics:\n"
                f"Sent: {stats.get('sent',0)}\n"
                f"Failed: {stats.get('failed',0)}\n"
                f"Skipped: {stats.get('skipped',0)}\n"
                f"Deleted: {stats.get('deleted',0)}\n"
                f"Last Message: {stats.get('last_message')}\n"
                f"Last Run: {stats.get('last_run')}\n"
            )


            msg += (
                "\n⚙️ Actions:\n"
                "1) 🟢 Start Route\n"
                "2) 🔴 Stop Route\n"
                "3) ✏️ Rename\n"
                "4) 📥 Manage Sources\n"
                "5) 📤 Manage Destinations\n"
                "6) 🔄 Sync\n"
                "7) ⚙️ Settings\n"
                "8) 🗑 Delete Route"
            )


            await panel_send(
                event,
                msg
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True




    if state == "route_manage":

        route_id = session.get("route_id")

        if not route_id:
            return True


        if text == "1":

            service.start(route_id)

            asyncio.create_task(
                run_sync(
                    client,
                    route_id
                )
            )

            await panel_send(
                event,
                "🟢 Route started\n🔄 Initial sync started"
            )

            return True


        if text == "2":

            service.stop(route_id)

            await panel_send(
                event,
                "🔴 Route stopped"
            )

            return True


        if text == "3":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_rename",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "✏️ Send new name"
            )

            return True


        if text == "4":

            route = service.get(route_id)

            if client:
                route = await refresh_route_channels(
                    client,
                    route
                )

            msg = "📥 Route Sources\n\nSources:\n\n"

            sources = route.get(
                "sources",
                []
            )

            for i, source_id in enumerate(
                sources,
                1
            ):
                letter = chr(
                    64 + i
                )

                msg += (
                    f"{letter}) Source channel\n"
                    f"   ID: `{source_id}`\n\n"
                )


            msg += (
                "\nActions:\n\n"
                "1) Add Source\n"
                "2) Remove Source"
            )


            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sources",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                msg
            )

            return True


        if text == "5":

            route = service.get(route_id)

            if client:
                route = await refresh_route_channels(
                    client,
                    route
                )

            msg = "📤 Route Destinations\n\nDestinations:\n\n"

            destinations = route.get(
                "destinations",
                []
            )

            for i, destination_id in enumerate(
                destinations,
                1
            ):
                letter = chr(
                    64 + i
                )

                msg += (
                    f"{letter}) Destination channel\n"
                    f"   ID: `{destination_id}`\n\n"
                )


            msg += (
                "\nActions:\n\n"
                "1) Add Destination\n"
                "2) Remove Destination"
            )


            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_destinations",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                msg
            )

            return True





        if text == "7":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_settings_menu",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                route_settings_menu_text()
            )

            return True



        if text == "6":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_menu",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "🔄 Route Sync\n\n"
                "1) ▶️ Sync Now\n"
                "2) ⚙️ Sync Settings\n"
                "3) 📊 Sync Status\n"
                "0) ⬅️ Back"
            )

            return True


        if text == "8":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_delete_confirm",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "⚠️ Type CONFIRM to delete route"
            )

            return True

    if state == "route_sync_menu":

        route_id = session.get(
            "route_id"
        )


        if text == "0":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "⬅️ Back to Route"
            )

            return True


        if text == "1":

            await panel_send(
                event,
                "🔄 Route sync started..."
            )

            asyncio.create_task(
                run_sync(
                    client,
                    route_id
                )
            )

            await panel_send(
                event,
                "✅ Sync running in background"
            )

            return True


        if text == "2":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_settings",
                    "route_id":route_id
                }
            )

            settings = get_route_settings(
                route_id
            )

            await panel_send(
                event,
                "⚙️ Sync Settings\n\n"
                f"Auto Sync: {settings['sync_enabled']}\n"
                f"Limit: {settings['sync_limit']}\n\n"
                "1) Enable Sync\n"
                "2) Disable Sync\n"
                "3) Change Limit\n"
                "0) Back"
            )

            return True


        if text == "3":

            settings = get_route_settings(
                route_id
            )

            await panel_send(
                event,
                "📊 Sync Status\n\n"
                f"Auto Sync: {settings['sync_enabled']}\n"
                f"Scan Limit: {settings['sync_limit']}"
            )

            return True



    if state == "route_sync_settings":

        route_id = session.get(
            "route_id"
        )


        if text == "0":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_menu",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                route_sync_menu_text()
            )

            return True


        if text == "1":

            set_route_setting(
                route_id,
                "sync_enabled",
                "true"
            )


            route = service.get(
                route_id
            )


            if route and route.get("status") == "running":

                asyncio.create_task(
                    run_sync(
                        client,
                        route_id
                    )
                )


            await panel_send(
                event,
                "✅ Auto Sync enabled\n"
                "🔄 Sync started if route is running\n\n"
                "⚙️ Sync Settings\n\n"
                "1) Enable Sync\n"
                "2) Disable Sync\n"
                "3) Change Limit\n"
                "0) Back"
            )

            return True


        if text == "2":

            set_route_setting(
                route_id,
                "sync_enabled",
                "false"
            )

            await panel_send(
                event,
                "✅ Auto Sync disabled\n\n"
                "⚙️ Sync Settings\n\n"
                "1) Enable Sync\n"
                "2) Disable Sync\n"
                "3) Change Limit\n"
                "0) Back"
            )

            return True


        if text == "3":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_limit",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "📌 Send new sync limit"
            )

            return True


    if state == "route_sync_limit":

        route_id = session.get(
            "route_id"
        )

        try:

            limit = int(text)

            if limit < 1:
                raise ValueError()


            set_route_setting(
                route_id,
                "sync_limit",
                str(limit)
            )


            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_sync_settings",
                    "route_id":route_id
                }
            )


            await panel_send(
                event,
                f"✅ Sync limit set: {limit}\n\n"
                "⚙️ Sync Settings\n\n"
                "1) Enable Sync\n"
                "2) Disable Sync\n"
                "3) Change Limit\n"
                "0) Back"
            )

        except:

            await panel_send(
                event,
                "❌ Send a valid positive number"
            )

        return True



    if state == "route_sources":

        route_id = session.get("route_id")

        if text == "1":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_add_source",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "📥 Send source ID"
            )

            return True


        if text == "2":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_remove_source",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "🗑 Send source ID to remove\nExample: -100123456789"
            )

            return True



    if state == "route_destinations":

        route_id = session.get("route_id")

        if text == "1":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_add_destination",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "📤 Send destination ID"
            )

            return True


        if text == "2":

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_remove_destination",
                    "route_id":route_id
                }
            )

            await panel_send(
                event,
                "🗑 Send destination ID to remove\nExample: -100123456789"
            )

            return True



    if state == "route_add_source":

        try:

            service.add_route_source(
                session["route_id"],
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":session["route_id"]
                }
            )

            await panel_send(
                event,
                "✅ Source added"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_add_destination":

        try:

            service.add_route_destination(
                session["route_id"],
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":session["route_id"]
                }
            )

            await panel_send(
                event,
                "✅ Destination added"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_remove_source":

        try:

            route = service.get(
                session["route_id"]
            )

            sources = route.get(
                "sources",
                []
            )

            source_id = int(text)

            if source_id not in sources:
                raise Exception("Invalid source ID")

            service.remove_route_source(
                session["route_id"],
                int(source_id)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":session["route_id"]
                }
            )

            await panel_send(
                event,
                "✅ Source removed"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True



    if state == "route_remove_destination":

        try:

            route = service.get(
                session["route_id"]
            )

            destinations = route.get(
                "destinations",
                []
            )

            destination_id = int(text)

            if destination_id not in destinations:
                raise Exception("Invalid destination ID")

            service.remove_route_destination(
                session["route_id"],
                int(destination_id)
            )

            set_panel_session(
                user_id,
                {
                    "menu":"routes",
                    "state":"route_manage",
                    "route_id":session["route_id"]
                }
            )

            await panel_send(
                event,
                "✅ Destination removed"
            )

        except Exception as e:

            await panel_send(
                event,
                f"❌ {e}"
            )

        return True




    # Main route menu options

    if text == "1":

        await panel_send(
            event,
            await routes_text(
                client
            )
        )

        return True



    if text == "2":

        set_panel_session(
            user_id,
            {
                "menu": "routes",
                "state": "route_name"
            }
        )

        await panel_send(
            event,
            "📝 Send route name"
        )

        return True



    if text == "3":

        routes = service.list_all()

        if not routes:

            await panel_send(
                event,
                "❌ No routes"
            )

            return True


        msg = "⚙️ Select Route\n\n"

        for i,r in enumerate(routes,1):

            status = "🟢" if r["enabled"] else "🔴"

            msg += (
                f"{i}) {status} {r['name']}\n"
            )


        set_panel_session(
            user_id,
            {
                "menu": "routes",
                "state": "route_edit_select"
            }
        )

        await panel_send(
            event,
            msg
        )

        return True



    if text == "8" and session.get("menu") == "routes":

        routes = service.list_all()

        if not routes:

            await panel_send(
                event,
                "🗑 No routes"
            )

            return True


        msg = "🗑 Delete Route\n\n"

        for i,r in enumerate(routes,1):

            status = "🟢" if r["enabled"] else "🔴"

            msg += (
                f"{i}) {status} {r['name']}\n"
                f"   ├ 📥 {len(r['sources'])} Sources\n"
                f"   └ 📤 {len(r['destinations'])} Destinations\n\n"
            )


        msg += (
            "0) ⬅️ Back\n\n"
            "Select route:"
        )


        set_panel_session(
            user_id,
            {
                "menu": "routes",
                "state": "route_delete"
            }
        )

        await panel_send(
            event,
            msg
        )

        return True



    if text == "4" and session.get("menu") == "routes":

        await panel_send(
            event,
            await routes_text(
                client
            )
        )

        return True


    return False
