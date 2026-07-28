from pathlib import Path

p = Path("core/telegram/panel/handlers/routes.py")

text = p.read_text()

old_import = """
from core.services.route_service import (
    create_transfer_route,
    disable_transfer_route,
    list_transfer_routes
)
"""

new_import = """
from core.services.route_service import (
    create_transfer_route,
    disable_transfer_route,
    list_transfer_routes
)

from core.services.channel_service import get_channels
from core.storage.channel_destination import list_destination_channels
"""

text = text.replace(old_import, new_import)


start = text.index("def routes_text():")

end = text.index("\n\n\nasync def handle_routes", start)


new_func = r'''
def routes_text():

    routes = list_transfer_routes()

    if not routes:
        return "🔀 No routes"


    sources = {
        c["channel_id"]: c
        for c in get_channels()
    }


    destinations = {
        d["channel_id"]: d
        for d in list_destination_channels()
    }


    text = "🔀 Transfer Routes\n\n"


    for i, r in enumerate(routes, 1):

        source_id = r["source"]
        destination_id = r["destination"]


        source = sources.get(source_id)
        destination = destinations.get(destination_id)


        source_name = (
            source.get("name")
            if source and source.get("name")
            else "Unknown"
        )


        destination_name = (
            destination.get("name")
            if destination and destination.get("name")
            else "Unknown"
        )


        source_status = (
            "🟢"
            if source and source.get("enabled")
            else "🔴"
        )


        destination_status = (
            "🟢"
            if destination and destination.get("enabled")
            else "🔴"
        )


        text += (
            f"{i}) {source_status} {source_name}\n"
            f"   `{source_id}`\n"
            f"➜ {destination_status} {destination_name}\n"
            f"   `{destination_id}`\n\n"
        )


    return text
'''


text = text[:start] + new_func + text[end:]

p.write_text(text)

print("routes display patched")
