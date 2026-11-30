import asyncio

from pyrogram import Client, filters
from pyrogram.types import Message

from ICC.helper.basic import edit_or_reply
from ICC.modules.help import add_command_help


async def _send_greeting(message: Message, art: str):
    # Ignore forwarded messages, matching the source plugin behaviour.
    if getattr(message, "forward_date", None):
        return
    try:
        await message.edit_text(art)
    except Exception:
        await message.reply_text(art)


@Client.on_message(filters.command("bye", ".") & filters.me)
async def bye_greeting(client: Client, message: Message):
    art = """ 
██████╗░██╗░░░██╗███████╗
██╔══██╗╚██╗░██╔╝██╔════╝
██████╦╝░╚████╔╝░█████╗░░
██╔══██╗░░╚██╔╝░░██╔══╝░░
██║░░██║░░░██║░░░███████╗
╚═╝░░╚═╝░░░╚═╝░░░╚══════╝
👋✨🄱🅈🄴✨👋
"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("welc", ".") & filters.me)
async def welcome_greeting(client: Client, message: Message):
    art = """
██╗██╗██╗██╗██╗██╗██╗██╗██╗██╗
██║██║██║██║██║██║██║██║██║██║
██║██║██║██║██║██║██║██║██║██║
╚═╝╚═╝╚═╝╚═╝╚═╝╚═╝╚═╝╚═╝╚═╝╚═╝
🎉✨🅆🄴🄻🄲🄾🄼🄴✨🎉
"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("love", ".") & filters.me)
async def love_greeting(client: Client, message: Message):
    art = """
██╗░░░░░░█████╗░██╗░░░██╗███████╗
██║░░░░░██╔══██╗██║░░░██║██╔════╝
██║░░░░░██║░░██║██║░░░██║█████╗░░
██║░░░░░██║░░██║██║░░░██║██╔══╝░░
███████╗╚█████╔╝╚██████╔╝███████╗
╚══════╝░╚════╝░░╚═════╝░╚══════╝
💖✨🄻🄾🅅🄴✨💖
"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("hii", ".") & filters.me)
async def hii_greeting(client: Client, message: Message):
    art = """
██╗░░██╗██╗
██║░░██║██║
███████║██║
██╔══██║██║
██║░░██║██║
╚═╝░░╚═╝╚═╝
🦋✨🄷🄴🄻🄻🄾✨🦋

"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("thanks", ".") & filters.me)
async def thanks_greeting(client: Client, message: Message):
    art = """
▀█▀ █░█ ▄▀█ █▄░█ █▄▀ █▀
░█░ █▀█ █▀█ █░▀█ █░█ ▄█
"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("ok", ".") & filters.me)
async def ok_greeting(client: Client, message: Message):
    art = """
░█████╗░██╗░░██╗
██╔══██╗██║░██╔╝
██║░░██║█████═╝░
██║░░██║██╔═██╗░
╚█████╔╝██║░╚██╗
░╚════╝░╚═╝░░╚═╝
🦋✨🄾🄺🄰🅈✨🦋
"""
    await _send_greeting(message, art)


@Client.on_message(filters.command("gn", ".") & filters.me)
async def good_night_greeting(client: Client, message: Message):
    art = (
        "░██████╗░███╗░░██╗\\n"
        "██╔════╝░████╗░██║\\n"
        "██║░░██╗░██╔██╗██║\\n"
        "╚██████╔╝██║░╚███║\\n"
        "░╚═════╝░╚═╝░░╚══╝\\n"
        "🦋✨🄶🄾🄾🄳 🄽🄸🄶🄷🅃✨🦋"
    )
    await _send_greeting(message, art)


add_command_help("emoji_greetings", [
    [".hii", "Show the big HELLO emoji art."],
    [".thanks", "Show the THANKS emoji art."],
    [".ok", "Show the sparkling OK emoji art."],
    [".gn", "Show the GOOD NIGHT emoji art."],
    [".bye", "Show the BYE emoji art."],
    [".welc", "Show the WELCOME emoji art."],
    [".love", "Show the LOVE emoji art."],
])
