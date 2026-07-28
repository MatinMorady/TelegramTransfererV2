from pathlib import Path


# 1) ساخت channel_sync جدید
p = Path("core/services/channel_sync.py")

p.write_text("""
from core.storage.channel_source import (
    list_source_channels,
    update_source_channel
)

from core.storage.channel_destination import (
    list_destination_channels,
    update_destination_channel
)


async def sync_source_names(client):

    dialogs = await client.get_dialogs()

    names = {}

    for d in dialogs:
        try:
            names[d.entity.id] = d.name
        except:
            pass


    for source in list_source_channels():

        channel_id = source["channel_id"]

        name = names.get(channel_id)

        if name and name != source["name"]:

            update_source_channel(
                channel_id,
                name=name
            )

            print(
                "Updated source:",
                channel_id,
                name
            )



async def sync_destination_names(client):

    dialogs = await client.get_dialogs()

    names = {}

    for d in dialogs:
        try:
            names[d.entity.id] = d.name
        except:
            pass


    for dest in list_destination_channels():

        channel_id = dest["channel_id"]

        name = names.get(channel_id)

        if name and name != dest["name"]:

            update_destination_channel(
                channel_id,
                name=name
            )

            print(
                "Updated destination:",
                channel_id,
                name
            )
""")


# 2) اصلاح sources.py
p = Path("core/telegram/panel/handlers/sources.py")

text = p.read_text()

text = text.replace(
    "f\"{i}) {status} {c.get('name') or 'Unknown')}\\n\"",
    "f\"{i}) {status} {c.get('name') or 'Unknown'}\\n\""
)

p.write_text(text)


# 3) اصلاح destinations.py
p = Path("core/telegram/panel/handlers/destinations.py")

text = p.read_text()

old = """
        text += (
            f"{i}) {status} {d['channel_id']}\\n"
        )
"""

new = """
        text += (
            f"{i}) {status} {d.get('name') or 'Unknown'}\\n"
            f"   `{d['channel_id']}`\\n\\n"
        )
"""

if old in text:
    text = text.replace(old,new)

p.write_text(text)


# 4) اضافه کردن sync به main.py
p = Path("main.py")

text = p.read_text()

if "sync_source_names" not in text:

    text = text.replace(
        "from core.system.live_monitor import start_live_checker",
        "from core.system.live_monitor import start_live_checker\nfrom core.services.channel_sync import sync_source_names, sync_destination_names"
    )

    text = text.replace(
        "    me = await client.get_me()\n",
        "    me = await client.get_me()\n\n    await sync_source_names(client)\n    await sync_destination_names(client)\n"
    )


p.write_text(text)


print("Patch completed")
