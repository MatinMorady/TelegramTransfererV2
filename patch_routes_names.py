from pathlib import Path

p = Path("core/telegram/panel/handlers/routes.py")

text = p.read_text()

old = '''def routes_text():

    routes = list_transfer_routes()
                                                               
    if not routes:
        return "🔀 No routes"

                                                               
    text = "🔀 Transfer Routes\\n\\n"

    for i, r in enumerate(routes, 1):
                                                               
        text += (
            f"{i}) "
            f"{r['source']} ➜ {r['destination']}\\n"
        )                                                      

    return text
'''

new = '''def routes_text():

    routes = list_transfer_routes()

    if not routes:
        return "🔀 No routes"


    from core.services.channel_service import get_channels


    channels = get_channels()


    names = {}

    for c in channels:
        names[c["channel_id"]] = (
            c.get("name")
            or "Unknown"
        )


    text = "🔀 Transfer Routes\\n\\n"


    for i, r in enumerate(routes, 1):

        source = r["source"]
        destination = r["destination"]


        source_name = names.get(
            source,
            "Unknown"
        )


        destination_name = names.get(
            destination,
            "Unknown"
        )


        text += (
            f"{i}) 🟢 {source_name}\\n"
            f"   `{source}`\\n"
            f"      ➜\\n"
            f"   🟢 {destination_name}\\n"
            f"   `{destination}`\\n\\n"
        )


    return text
'''

if old not in text:
    print("old block not found")
else:
    text = text.replace(old,new)
    p.write_text(text)
    print("routes names patch done")
