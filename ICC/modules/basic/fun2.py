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
    await _art(message, art)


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


@Client.on_message(filters.command("lovestory", ".") & filters.me)
async def lovestory_fun(client: Client, message: Message):
    frames = [
        "1 ❤️ love story",
        "  😐             😕 \\n/👕\\         <👗\\ \\n 👖               /|",
        "  😉          😳 \\n/👕\\       /👗\\ \\n  👖            /|",
        "  😚            😒 \\n/👕\\         <👗> \\n  👖             /|",
        "  😍         ☺️ \\n/👕\\      /👗\\ \\n  👖          /|",
        "  😍          😍 \\n/👕\\       /👗\\ \\n  👖           /|",
        "  😘   😊 \\n /👕\\/👗\\ \\n   👖   /|",
        "😳  😁 \\n /|\\ /👙\\ \\n /     / |",
        "😈    /😰\\ \\n<|\\      👙 \\n /🍆    / |",
        "😅 \\n/(),✊😮 \\n /\\         _/\\\\/|",
        "😎 \\n/\\\\_,__😫 \\n  //    //       \\\\",
        "😖 \\n/\\\\_,💦_😋  \\n  //         //        \\\\",
        "  😭      ☺️ \\n  /|\\   /(👶)\\ \\n  /!\\   / \\ ",
        "The End 😂...",
    ]
    await _play(message, frames, 3, repeat=103, initial="Starting asf")

@Client.on_message(filters.command("bf", ".") & filters.me)
async def bf_fun(client: Client, message: Message):
    args = (message.text or "").split(maxsplit=1)
    arg = args[1] if len(args) > 1 else None
    if arg is None:
        choice = random.randint(0, 3)
        if choice == 0:
            return await edit_or_reply(message, "┏━━━┓\n┃┏━━┛\n┃┗━━┓\n┃┏━━┛\n┃┃\n┗┛")
        if choice == 1:
            return await edit_or_reply(message, "╭━━━╮\n┃╭━━╯\n┃╰━━╮\n┃╭━━╯\n┃┃\n╰╯")
        arg = "F"
    output = ""
    for line in [5, 1, 1, 4, 1, 1, 1]:
        output += (arg * max(round(line / len(arg)), 1)) + "\n"
    await edit_or_reply(message, chr(96) + output + chr(96))


@Client.on_message(filters.command("session", ".") & filters.me)
async def session_fun(client: Client, message: Message):
    await edit_or_reply(
        message,
        "**telethon.errors.rpcerrorlist.AuthKeyDuplicatedError: The authorization key (session file) "
        "was used under two different IP addresses simultaneously, and can no longer be used. "
        "Use the same session exclusively, or use different sessions (caused by GetMessagesRequest)**",
    )


@Client.on_message(filters.command("ftext", ".") & filters.me)
async def ftext_fun(client: Client, message: Message):
    args = (message.text or "").split(maxsplit=1)
    value = args[1] if len(args) > 1 else ""
    if value:
        art = "\n".join([
            value * 8, value * 8, value * 2, value * 2, value * 2, value * 6,
            value * 6, value * 2, value * 2, value * 2, value * 2, value * 2,
        ])
    else:
        art = "╭━━━╮\n┃╭━━╯\n┃╰━━╮\n┃╭━━╯\n┃┃\n╰╯\n"
    await edit_or_reply(message, art)


@Client.on_message(filters.command("cat", ".") & filters.me)
async def cat_fun(client: Client, message: Message):
    await edit_or_reply(message, await asyncio.to_thread(nekos.textcat))


@Client.on_message(filters.command("why", ".") & filters.me)
async def why_fun(client: Client, message: Message):
    await edit_or_reply(message, await asyncio.to_thread(nekos.why))


@Client.on_message(filters.command("fact", ".") & filters.me)
async def fact_fun(client: Client, message: Message):
    await edit_or_reply(message, await asyncio.to_thread(nekos.fact))


add_command_help("fun2", [
    [".pat [reply/username]", "Send a random pat image, optionally with a caption."],
    [".join", "Show the original joined ASCII art."],
    [".pay", "Show the original payment ASCII art."],
    [".climb", "Show the original climbing ASCII art."],
    [".aag", "Show the original fire ASCII art."],
    [".push", "Show the original pushing ASCII art."],
    [".work", "Show the original work ASCII art."],
    [".ohh", "Show the original long ASCII art."],
    [".lovestory", "Play the source love-story animation."],
    [".bf [text]", "Render the original F-style text art."],
    [".session", "Show the original session error text."],
    [".ftext [text]", "Render text in the original F-style block."],
    [".cat", "Send random cat text art."],
    [".why", "Send a random funny question."],
    [".fact", "Send a random fact."],
])
