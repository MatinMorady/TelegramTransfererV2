from core.telegram.panel.compat.session import set_panel_session
from core.telegram.panel.utils import entity_title
from core.routes import service
from core.routes.settings_service import (
    get_route_settings,
    set_route_setting
)


async def routes_text(client=None):

    routes = service.list_all()

    if not routes:
        return "🔀 No routes"

    text = "🔀 Transfer Routes\n\n"

    for i, r in enumerate(routes, 1):

        status = "🟢" if r["enabled"] else "🔴"

        text += (
            f"{i}) {status} {r['name']}\n"
            f"   ID: `{r['id']}`\n\n"
            f"   Sources:\n"
        )

        for s in r["sources"]:

            title = "Unknown"

            if client:
                found = await entity_title(
                    client,
                    s
                )

                if found:
                    title = found

            text += (
                f"   ├ {title}\n"
                f"   │  ID: `{s}`\n"
            )

        text += "\n   Destinations:\n"

        for d in r["destinations"]:

            title = "Unknown"

            if client:
                found = await entity_title(
                    client,
                    d
                )

                if found:
                    title = found

            text += (
                f"   └ {title}\n"
                f"      ID: `{d}`\n"
            )

        text += "\n"

    return text




def route_settings_text(route_id):

    settings = get_route_settings(
        route_id
    )

    text = "⚙️ Route Settings\n\n"

    for k,v in settings.items():

        text += (
            f"{k}: `{v}`\n"
        )

    return text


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

    if text == "0":

        set_panel_session(
            user_id,
            {
                "menu": "main"
            }
        )

        await event.reply(
            "🤖 Telegram Transferer"
        )

        return True


    if text == "1" and session.get("menu") != "route_delete":

        set_panel_session(
            user_id,
            {
                "menu": "route_name"
            }
        )

        await event.reply(
            "📝 Send route name"
        )

        return True


    if text == "2" and session.get("menu") == "routes":

        routes = service.list_all()

        if not routes:
            await event.reply(
                "❌ No routes"
            )
            return True


        msg="✏️ Select Route\n\n"

        for i,r in enumerate(routes,1):

            msg += (
                f"{i}) {r["name"]}\\n"
            )


        set_panel_session(
            user_id,
            {
                "menu":"route_edit_select"
            }
        )


        await event.reply(
            msg
        )

        return True



    if text == "3":

        routes = service.list_all()

        if not routes:
            await event.reply(
                "🗑 No routes"
            )

            return True


        msg = "🗑 Delete Route\n\n"


        for i, r in enumerate(routes, 1):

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
                "menu": "route_delete"
            }
        )


        await event.reply(
            msg
        )

        return True


    if session.get("menu") == "route_name":

        route = service.create(text)

        set_panel_session(
            user_id,
            {
                "menu": "route_source",
                "route_id": route
            }
        )

        await event.reply(
            "📥 Send source id"
        )

        return True


    if session.get("menu") == "route_source":

        try:

            service.add_route_source(
                session["route_id"],
                int(text)
            )

            set_panel_session(
                user_id,
                {
                    "menu": "route_destination",
                    "route_id": session["route_id"]
                }
            )

            await event.reply(
                "📤 Send destination id"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True


    if session.get("menu") == "route_destination":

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

            await event.reply(
                "✅ Route created"
            )

        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )

        return True


    if text == "4":

        await event.reply(
            await routes_text(
                client
            )
        )

        return True


    if session.get("menu") == "route_delete":

        try:

            route = get_route_by_index(
                int(text)
            )

            if not route:

                await event.reply(
                    "❌ Invalid route number"
                )

                return True


            set_panel_session(
                user_id,
                {
                    "menu": "route_delete_confirm",
                    "route_id": route["id"]
                }
            )


            msg = (
                "🗑 Delete Route Preview\n\n"
                f"🔀 Name:\n{route['name']}\n\n"
                f"🆔 ID:\n{route['id']}\n\n"
                "📥 Sources:\n"
            )


            for i, s_id in enumerate(route["sources"], 1):

                title = await entity_title(
                    client,
                    s_id
                ) if client else "Unknown"

                msg += (
                    f"{i}) {title}\n"
                    f"   ID: `{s_id}`\n"
                )


            msg += "\n📤 Destinations:\n"


            for i, d_id in enumerate(route["destinations"], 1):

                title = await entity_title(
                    client,
                    d_id
                ) if client else "Unknown"

                msg += (
                    f"{i}) {title}\n"
                    f"   ID: `{d_id}`\n"
                )


            msg += (
                "\n⚠️ This action cannot be undone.\n\n"
                "Type CONFIRM to delete."
            )


            await event.reply(
                msg
            )


        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )


        return True



    if session.get("menu") == "route_delete_confirm":

        if text != "CONFIRM":

            await event.reply(
                "❌ Delete cancelled"
            )

            set_panel_session(
                user_id,
                {
                    "menu": "routes"
                }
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


            await event.reply(
                "✅ Route deleted"
            )


        except Exception as e:

            await event.reply(
                f"❌ {e}"
            )


        return True


    return False
