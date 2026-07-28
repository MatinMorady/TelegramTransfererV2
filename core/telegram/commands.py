import asyncio
import logging
import json
from telethon import events

logger = logging.getLogger('TelegramTransferer')

from core.storage.logger import get_logs
from core.storage.admin_manager import is_admin as db_is_admin
from core.system import controller
from core.transfer.autodelete import delete_after

from core.system.config_manager import (
    load_config,
    save_config
)

from core.telegram.channel_manager import (
    create_source_channel_channel,
    delete_source_channel_channel,
    add_destination_channel,
    remove_destination_channel,
    get_source_channels,
    get_destination_channels
)


def is_admin(event):

    return db_is_admin(
        event.sender_id
    )




async def temp_reply(event, text, seconds=None):

    cfg = load_config()

    auto = cfg.get("auto_delete", {})

    if not auto.get("enabled", False):
        return await event.reply(text)

    if seconds is None:
        seconds = auto.get("seconds", 60)

    if event.chat_id != event.sender_id:
        return await event.reply(text)

    msg = await event.reply(text)

    asyncio.create_task(
        delete_after(msg, seconds)
    )

    asyncio.create_task(
        delete_after(event.message, seconds)
    )

    return msg


async def start_commands(client):

    logger.info("🤖 Command system loaded")


    @client.on(events.NewMessage(pattern=r"^/status$"))
    async def status(event):

        if not is_admin(event):
            return

        cfg = load_config()

        await temp_reply(event, 
            "🤖 TelegramTransferer Status\n\n"
            f"🟢 Mode: {cfg.get('mode')}\n"
            f"📂 Sources: {len(cfg.get('sources', []))}\n"
            f"📥 Destinations: {len(cfg.get('destinations', []))}\n"
            f"⚡ Live: {cfg.get('live_check', {}).get('enabled')}\n"
            f"⏱ Interval: {cfg.get('live_check', {}).get('interval')}s\n"
            f"⏳ Delay: {cfg.get('transfer_delay', 0)}s\n"
            f"📊 Limit: {cfg.get('check_limit', 1000)}\n"
            f"🗑 Auto Delete: {cfg.get('auto_delete', {}).get('enabled', False)}\n"
            f"⏳ Delete Time: {cfg.get('auto_delete', {}).get('seconds', 60)}s\n"
            f"⏸ Running: {controller.status()}"
        )



    @client.on(events.NewMessage(pattern=r"^/config$"))
    async def config(event):

        if not is_admin(event):
            return

        cfg = load_config()

        await temp_reply(event, 
            "⚙️ TelegramTransferer Config\n\n"
            f"{json.dumps(cfg, indent=2, ensure_ascii=False)}"
        )



    @client.on(events.NewMessage(pattern=r"^/count$"))
    async def count(event):

        if not is_admin(event):
            return

        cfg = load_config()

        await temp_reply(event, 
            "🔢 TelegramTransferer Count\n\n"
            f"📂 Sources: {len(cfg.get('sources', []))}\n"
            f"📥 Destinations: {len(cfg.get('destinations', []))}"
        )



    @client.on(events.NewMessage(pattern=r"^/sources$"))
    async def sources(event):

        if not is_admin(event):
            return

        cfg = load_config()

        text = "\n".join(
            str(x) for x in get_source_channels()
        )

        await temp_reply(event, 
            "📂 Sources:\n\n" + (text or "Empty")
        )



    @client.on(events.NewMessage(pattern=r"^/destinations$"))
    async def destinations(event):

        if not is_admin(event):
            return

        cfg = load_config()

        text = "\n".join(
            str(x) for x in get_destination_channels()
        )

        await temp_reply(event, 
            "📥 Destinations:\n\n" + (text or "Empty")
        )



    @client.on(events.NewMessage(pattern=r"^/mode (copy|forward|forward_clean)$"))
    async def mode(event):

        if not is_admin(event):
            return

        value = event.pattern_match.group(1)

        cfg = load_config()

        cfg["mode"] = value

        save_config(cfg)

        await temp_reply(event, 
            f"🔄 Mode changed:\n{value}"
        )



    @client.on(events.NewMessage(pattern=r"^/interval (\d+)$"))
    async def interval(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        cfg = load_config()

        cfg.setdefault(
            "live_check",
            {}
        )

        cfg["live_check"]["interval"] = value

        save_config(cfg)

        await temp_reply(event, 
            f"⏱ Interval changed:\n{value}s"
        )



    @client.on(events.NewMessage(pattern=r"^/delay (\d+)$"))
    async def delay(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        cfg = load_config()

        cfg["transfer_delay"] = value

        save_config(cfg)

        await temp_reply(event, 
            f"⏳ Transfer Delay changed:\n{value}s"
        )



    @client.on(events.NewMessage(pattern=r"^/limit (\d+)$"))
    async def limit(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        cfg = load_config()

        cfg["check_limit"] = value

        save_config(cfg)

        await temp_reply(event, 
            f"📊 Scan Limit changed:\n{value} messages"
        )



    @client.on(events.NewMessage(pattern=r"^/live_on$"))
    async def live_on(event):

        if not is_admin(event):
            return

        cfg = load_config()

        cfg["live_check"]["enabled"] = True

        save_config(cfg)

        await temp_reply(event, 
            "⚡ Live Check Enabled"
        )



    @client.on(events.NewMessage(pattern=r"^/live_off$"))
    async def live_off(event):

        if not is_admin(event):
            return

        cfg = load_config()

        cfg["live_check"]["enabled"] = False

        save_config(cfg)

        await temp_reply(event, 
            "⏹ Live Check Disabled"
        )



    @client.on(events.NewMessage(pattern=r"^/pause$"))
    async def pause(event):

        if not is_admin(event):
            return

        controller.stop()

        await temp_reply(event, 
            "⏸ Transfer paused"
        )



    @client.on(events.NewMessage(pattern=r"^/resume$"))
    async def resume(event):

        if not is_admin(event):
            return

        controller.start()

        await temp_reply(event, 
            "▶️ Transfer resumed"
        )



    @client.on(events.NewMessage(pattern=r"^/logs$"))
    async def logs(event):

        if not is_admin(event):
            return

        await temp_reply(event, 
            "📜 TelegramTransferer Logs\n\n"
            + get_logs()
        )



    @client.on(events.NewMessage(pattern=r"^/stats$"))
    async def stats(event):

        if not is_admin(event):
            return

        await temp_reply(event, 
            "📈 Statistics\n\n"
            f"Messages sent: {controller.messages_sent}\n"
            f"Last transfer: {controller.last_transfer}"
        )





    @client.on(events.NewMessage(pattern=r"^/create_source_channel (-?\d+)$"))
    async def create_source_channel(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        if value not in get_source_channels():

            create_source_channel_channel(value)

            await temp_reply(
                event,
                f"📂 Source added:\n{value}"
            )

        else:
            await temp_reply(
                event,
                "⚠️ Source already exists"
            )



    @client.on(events.NewMessage(pattern=r"^/delete_source_channel (-?\d+)$"))
    async def delete_source_channel(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        if value in get_source_channels():

            delete_source_channel_channel(value)

            await temp_reply(
                event,
                f"🗑 Source removed:\n{value}"
            )

        else:
            await temp_reply(
                event,
                "⚠️ Source not found"
            )



    @client.on(events.NewMessage(pattern=r"^/add_destination (-?\d+)$"))
    async def add_destination(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        if value not in get_destination_channels():

            add_destination_channel(value)

            await temp_reply(
                event,
                f"📥 Destination added:\n{value}"
            )

        else:
            await temp_reply(
                event,
                "⚠️ Destination already exists"
            )



    @client.on(events.NewMessage(pattern=r"^/remove_destination (-?\d+)$"))
    async def remove_destination(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        if value in get_destination_channels():

            remove_destination_channel(value)

            await temp_reply(
                event,
                f"🗑 Destination removed:\n{value}"
            )

        else:
            await temp_reply(
                event,
                "⚠️ Destination not found"
            )



    @client.on(events.NewMessage(pattern=r"^/autodelete_on$"))
    async def autodelete_on(event):

        if not is_admin(event):
            return

        cfg = load_config()

        cfg.setdefault("auto_delete", {})

        cfg["auto_delete"]["enabled"] = True

        save_config(cfg)

        await temp_reply(
            event,
            "🗑 Auto Delete Enabled"
        )


    @client.on(events.NewMessage(pattern=r"^/autodelete_off$"))
    async def autodelete_off(event):

        if not is_admin(event):
            return

        cfg = load_config()

        cfg.setdefault("auto_delete", {})

        cfg["auto_delete"]["enabled"] = False

        save_config(cfg)

        await temp_reply(
            event,
            "⏹ Auto Delete Disabled"
        )


    @client.on(events.NewMessage(pattern=r"^/autodelete_time (\d+)$"))
    async def autodelete_time(event):

        if not is_admin(event):
            return

        value = int(event.pattern_match.group(1))

        cfg = load_config()

        cfg.setdefault("auto_delete", {})

        cfg["auto_delete"]["seconds"] = value

        save_config(cfg)

        await temp_reply(
            event,
            f"⏳ Auto Delete Time: {value}s"
        )


    @client.on(events.NewMessage(pattern=r"^/help$"))
    async def help_cmd(event):

        if not is_admin(event):
            return

        text = (
            "🤖 TelegramTransferer Commands\n\n"

            "📊 Status\n"
            "`/status`\n\n"

            "⚙️ Config\n"
            "`/config`\n\n"

            "📂 Sources\n"
            "`/sources`\n"
            "`/create_source_channel ID`\n"
            "`/delete_source_channel ID`\n\n"

            "📥 Destinations\n"
            "`/destinations`\n"
            "`/add_destination ID`\n"
            "`/remove_destination ID`\n\n"

            "🔢 Count\n"
            "`/count`\n\n"

            "🔄 Change Mode\n"
            "`/mode copy`\n"
            "`/mode forward`\n`/mode forward_clean`\n\n"

            "⏱ Change Interval\n"
            "`/interval 30`\n\n"

            "⏳ Transfer Delay\n"
            "`/delay 30`\n\n"

            "📊 Scan Limit\n"
            "`/limit 100`\n\n"

            "⚡ Live Check\n"
            "`/live_on`\n"
            "`/live_off`\n\n"

            "🗑 Auto Delete\n"
            "`/autodelete_on`\n"
            "`/autodelete_off`\n"
            "`/autodelete_time 60`\n\n"

            "⏸ System\n"
            "`/pause`\n"
            "`/resume`\n\n"

            "📈 Statistics\n"
            "`/stats`\n\n"

            "📜 Logs\n"
            "`/logs`"
        )

        await temp_reply(event, text)
