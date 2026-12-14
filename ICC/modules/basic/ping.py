import asyncio
import time
from datetime import datetime

import speedtest
from pyrogram import Client, filters
from pyrogram.types import Message

from ICC import StartTime, app, SUDO_USER
from ICC.helper.PyroHelpers import SpeedConvert
from ICC.modules.bot.inline import get_readable_time

from ICC.modules.help import add_command_help

class WWW:
    SpeedTest = (
        "Speedtest started at `{start}`\n\n"
        "Ping:\n{ping} ms\n\n"
        "Download:\n{download}\n\n"
        "Upload:\n{upload}\n\n"
        "ISP:\n__{isp}__"
    )

    NearestDC = "Country: `{}`\n" "Nearest Datacenter: `{}`\n" "This Datacenter: `{}`"

def _run_speedtest():
    tester = speedtest.Speedtest()
    tester.get_best_server()
    tester.download()
    tester.upload()
    return tester.results.dict()


@Client.on_message(
    filters.command(["speedtest"], ".") & (filters.me | filters.user(SUDO_USER))
)
async def speed_test(client: Client, message: Message):
    status = await message.reply_text("Running speed test…")
    try:
        await message.delete()
    except Exception:
        pass
    try:
        results = await asyncio.to_thread(_run_speedtest)
        await status.edit_text(
            WWW.SpeedTest.format(
                start=results["timestamp"],
                ping=results["ping"],
                download=SpeedConvert(results["download"]),
                upload=SpeedConvert(results["upload"]),
                isp=results["client"].get("isp", "Unknown"),
            )
        )
    except Exception as exc:
        await status.edit_text(f"Speed test failed: {type(exc).__name__}: {str(exc)[:250]}")


@Client.on_message(
    filters.command(["ping"], ".") & (filters.me | filters.user(SUDO_USER))
)
async def pingme(client: Client, message: Message):
    uptime = await get_readable_time((time.time() - StartTime))
    start = datetime.now()
    xx = await message.reply_text("**0% ▒▒▒▒▒▒▒▒▒▒**")
    try:
       await message.delete()
    except:
       pass
    await xx.edit("**20% ██▒▒▒▒▒▒▒▒**")
    await xx.edit("**40% ████▒▒▒▒▒▒**")
    await xx.edit("**60% ██████▒▒▒▒**")
    await xx.edit("**80% ████████▒▒**")
    await xx.edit("**100% ██████████**")
    end = datetime.now()
    duration = (end - start).total_seconds() * 1000
    await xx.edit(
        f"❏ **╰☞ 𝗣𝗢𝗡𝗚™╮**\n"
        f"├• **╰☞** - `%sms`\n"
        f"├• **╰☞ -** `{uptime}` \n"
        f"└• **╰☞:** {client.me.mention}" % (duration)
    )


add_command_help(
    "ping",
    [
        ["ping", "Check bot alive or not."],
    ],
)
