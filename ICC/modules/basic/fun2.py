import asyncio
import io
import random
from urllib.parse import quote

import nekos
import requests
from pyrogram import Client, filters
from pyrogram.errors import FloodWait
from pyrogram.types import Message

from ICC.helper.basic import edit_or_reply
from ICC.modules.help import add_command_help


async def _edit(message, frame):
    try:
        await message.edit_text(frame)
    except FloodWait as wait:
        await asyncio.sleep(wait.value)
        await message.edit_text(frame)


async def _art(message, text):
    if message.reply_to_message:
        await message.reply_to_message.reply_text(text)
        await message.delete()
    else:
        await edit_or_reply(message, text)


async def _play(message, frames, delay, repeat=None, initial=None):
    sent = await edit_or_reply(message, initial or frames[0])
    for i in range(len(frames) if repeat is None else repeat):
        await asyncio.sleep(delay)
        await _edit(sent, frames[i % len(frames)])


@Client.on_message(filters.command("pat", ".") & filters.me)
async def pat_fun(client: Client, message: Message):
    username = " ".join(message.command[1:]).strip() if len(message.command) > 1 else ""
    reply = message.reply_to_message
    if not username and not reply:
        return await edit_or_reply(message, "Reply to a message or provide username")
    try:
        data = await asyncio.to_thread(requests.get, "https://headp.at/js/pats.json", timeout=20)
        data.raise_for_status()
        image_name = quote(random.choice(data.json()))
        result = await asyncio.to_thread(requests.get, "https://headp.at/pats/" + image_name, timeout=30)
        result.raise_for_status()
        photo = io.BytesIO(result.content)
        photo.name = "pat.jpg"
        await message.delete()
        await client.send_photo(message.chat.id, photo, caption=username or None,
                                reply_to_message_id=reply.id if reply else None)
    except Exception as exc:
        await message.reply_text("Pat image could not be loaded: " + str(exc)[:160])


@Client.on_message(filters.command("join", ".") & filters.me)
async def join_fun(client: Client, message: Message):
    art = r"""`━━━━━┓ 
┓┓┓┓┓┃
┓┓┓┓┓┃　ヽ○ノ ⇦ Me When You Joined 
┓┓┓┓┓┃.     /　
┓┓┓┓┓┃ ノ) 
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃
┓┓┓┓┓┃`"""
    await _art(message, art)


@Client.on_message(filters.command("pay", ".") & filters.me)
async def pay_fun(client: Client, message: Message):
    art = """`█▀▀▀▀▀█░▀▀░░░█░░░░█▀▀▀▀▀█
█░███░█░█▄░█▀▀░▄▄░█░███░█
█░▀▀▀░█░▀█▀▀▄▀█▀▀░█░▀▀▀░█
▀▀▀▀▀▀▀░▀▄▀▄▀▄█▄▀░▀▀▀▀▀▀▀
█▀█▀▄▄▀░█▄░░░▀▀░▄█░▄▀█▀░▀
░█▄▀░▄▀▀░░░▄▄▄█░▀▄▄▄▀▄▄▀▄
░░▀█░▀▀▀▀▀▄█░▄░████ ██▀█▄
▄▀█░░▄▀█▀█▀░█▄▀░▀█▄██▀░█▄
░░▀▀▀░▀░█▄▀▀▄▄░▄█▀▀▀█░█▀▀
█▀▀▀▀▀█░░██▀█░░▄█░▀░█▄░██
█░███░█░▄▀█▀██▄▄▀▀█▀█▄░▄▄
█░▀▀▀░█░█░░▀▀▀░█░▀▀▀▀▄█▀░
▀▀▀▀▀▀▀░▀▀░░▀░▀░░░▀▀░▀▀▀▀`"""
    await _art(message, chr(96) + art + chr(96))


@Client.on_message(filters.command("climb", ".") & filters.me)
async def climb_fun(client: Client, message: Message):
    slash = chr(92)
    art = "😏/" + "\n /▌ \n/ " + slash + "n████\n" + "╬╬\n" * 6 + "╬╬" + slash + "😦\n╬╬/▌\n╬╬/" + slash
    await _art(message, chr(96) + art + chr(96))


@Client.on_message(filters.command("aag", ".") & filters.me)
async def aag_fun(client: Client, message: Message):
    slash = chr(92)
    art = "😲💨  🔥\n/|" + slash + "     🔥🔥\n/ " + slash + "   🔥🔥🔥"
    await _art(message, chr(96) + art + chr(96))


@Client.on_message(filters.command("work", ".") & filters.me)
async def work_fun(client: Client, message: Message):
    art = "📔📚           📚\n📓📚📖  😫  📚📚📓\n📕📚📚  📝  📗💻📘\n📖⁣📖📖📖📖📖📖📖📖"
    await _art(message, chr(96) + art + chr(96))


@Client.on_message(filters.command("push", ".") & filters.me)
async def push_fun(client: Client, message: Message):
    slash = chr(92)
    art = ".      😎\n          |" + slash + "👐\n         / " + slash + "\n━━━━━┓ ＼＼ \n┓┓┓┓┓┃\n┓┓┓┓┓┃ ヽ😩ノ\n┓┓┓┓┓┃ 　 /　\n┓┓┓┓┓┃  ノ)　\n" + "┓┓┓┓┓┃\n" * 11
    await _art(message, chr(96) + art + chr(96))


@Client.on_message(filters.command("ohh", ".") & filters.me)
async def ohh_fun(client: Client, message: Message):
    art = "\n".join([
        "´´´´´████████´´",
        "´´`´███▒▒▒▒███´´´´´",
        "´´´███▒●▒▒●▒██´´´",
        "´´´███▒▒👄▒▒██´´",
        "´´█████▒▒████´´´´´",
        "´█████▒▒▒▒███´´",
        "█████▒▒▒▒▒▒███´´´´",
        "´´▓▓▓▓▓▓▓▓▓▓▓▓▓▒´´",
        "´´▒▒▒▒▓▓▓▓▓▓▓▓▓▒´´´´´",
        "´.▒▒▒´´▓▓▓▓▓▓▓▓▒´´´´´",
        "´.▒▒´´´´▓▓▓▓▓▓▓▒",
        "..▒▒.´´´´▓▓▓▓▓▓▓▒",
        "´▒▒▒▒▒▒▒▒▒▒▒▒",
        "´´´´´´´´´███████´´´´",
        "´´´´´´´´████████´´´´´´",
        "´´´´´´´█████████´´´´´",
        "´´´´´´██████████´´´",
        "´´´´´´██████████´´",
        "´´´´´´´█████████´",
        "´´´´´´´█████████´´",
        "´´´´´´´´████████´´´",
        "´´´´´´´´´´´▒▒▒▒▒´´´",
        "´´´´´´´´´´▒▒▒▒▒´´´",
        "´´´´´´´´´´▒▒▒▒▒´´´",
        "´´´´´´´´´´▒▒´▒▒´´´",
        "´´´´´´´´´▒▒´´▒▒´´´",
        "´´´´´´´´´´▒▒´´´▒▒´´´",
        "´´´´´´´´´▒▒´´´▒▒´´´",
        "´´´´´´´´▒▒´´´´´▒▒´´´",
        "´´´´´´´´▒▒´´´´´´▒▒´´´",
        "´´´´´´´´███´´´´███´´´",
        "´´´´´´´´████´´███´´´",
    ])
    await _art(message, chr(96) + art + chr(96))
