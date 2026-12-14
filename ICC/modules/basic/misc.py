import asyncio
from datetime import datetime
from platform import python_version

from pyrogram import __version__, filters, Client
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from config import ALIVE_PIC, ALIVE_TEXT, OWNER_ID, REPO_URL
from ICC import START_TIME, app
from ICC import SUDO_USER
from ICC.helper.PyroHelpers import ReplyCheck
from ICC.modules.help import add_command_help
from ICC.modules.bot.inline import get_readable_time

alive_logo = ALIVE_PIC or "https://telegra.ph/file/cc0890d0876bc18c19e05.jpg"

txt = (
    "✦ **𝐈𝐂𝐂 𝐔sᴇʀʙᴏᴛ** ✦\n\n"
    "❏ **𝐕ᴇʀsɪᴏɴ:** `2.1`\n"
    "├• **𝐔ᴘᴛɪᴍᴇ:** `{uptime}`\n"
    f"├• **𝐏ʏᴛʜᴏɴ:** `{python_version()}`\n"
    f"├• **𝐏ʏʀᴏɢʀᴀᴍ:** `{__version__}`\n"
    "└• **𝐒ᴛᴀᴛᴜs:** `Online`"
)

alive_buttons = InlineKeyboardMarkup([
    [
        InlineKeyboardButton("𝐎ᴡɴᴇʀ", url=f"tg://user?id={OWNER_ID}") if OWNER_ID else InlineKeyboardButton("𝐎ᴡɴᴇʀ", url="https://t.me/govindofficialmp"),
        InlineKeyboardButton("𝐑ᴇᴘᴏ", url=REPO_URL or "https://github.com/GOVIND-BOTS/Govinduserbot"),
    ],
    [
        InlineKeyboardButton("𝐒ᴜᴘᴘᴏʀᴛ 𝐆ʀᴏᴜᴘ", url="https://t.me/GOVIND_BOTS"),
        InlineKeyboardButton("𝐔ᴘᴅᴀᴛᴇ 𝐂ʜᴀɴɴᴇʟ", url="https://t.me/govindofficialmp"),
    ],
])

@Client.on_message(
    filters.command(["alive", "awake"], ".") & (filters.me | filters.user(SUDO_USER))
)
async def alive(client: Client, message: Message):
    try:
        assistant = await app.get_me()
        if not assistant.username:
            raise RuntimeError("Assistant bot must have a public username.")
        results = await client.get_inline_bot_results(assistant.username, "alive")
        if not results.results:
            raise RuntimeError("Assistant bot returned no Alive result.")
        await client.send_inline_bot_result(
            chat_id=message.chat.id,
            query_id=results.query_id,
            result_id=results.results[0].id,
            reply_to_message_id=ReplyCheck(message),
        )
        try:
            await message.delete()
        except Exception:
            pass
    except Exception as exc:
        error = str(exc)
        hint = "Enable Inline Mode for the assistant bot using @BotFather → /setinline." if "BOT_INLINE_DISABLED" in error or "inline" in error.lower() else "Check assistant bot username and inline handler."
        await message.reply_text(f"**Unable to send Alive card.**\n{hint}\n\n`{error}`", disable_web_page_preview=True)
@Client.on_message(filters.command("repo", ".") & filters.me)
async def repo(bot: Client, message: Message):
    await message.edit("⚡")
    await asyncio.sleep(1)
    await message.edit("Fetching Source Code.....")
    await asyncio.sleep(1)
    await message.edit(f"Here is the ICC USERBOT source code:\n{REPO_URL}\nGive the repository a ⭐")


@Client.on_message(filters.command("creator", ".") & filters.me)
async def creator(bot: Client, message: Message):
    await message.edit("https://gitHub.com/itz-icc")


@Client.on_message(filters.command(["uptime", "up"], ".") & filters.me)
async def uptime(bot: Client, message: Message):
    now = datetime.now()
    current_uptime = now - START_TIME
    await message.edit(f"Uptime ⚡\n" f"```{str(current_uptime).split('.')[0]}```")


@Client.on_message(filters.command("id", ".") & filters.me)
async def get_id(bot: Client, message: Message):
    file_id = None
    user_id = None

    if message.reply_to_message:
        rep = message.reply_to_message

        if rep.audio:
            file_id = f"**File ID**: `{rep.audio.file_id}`"
            file_id += "**File Type**: `audio`"

        elif rep.document:
            file_id = f"**File ID**: `{rep.document.file_id}`"
            file_id += f"**File Type**: `{rep.document.mime_type}`"

        elif rep.photo:
            file_id = f"**File ID**: `{rep.photo.file_id}`"
            file_id += "**File Type**: `photo`"

        elif rep.sticker:
            file_id = f"**Sicker ID**: `{rep.sticker.file_id}`\n"
            if rep.sticker.set_name and rep.sticker.emoji:
                file_id += f"**Sticker Set**: `{rep.sticker.set_name}`\n"
                file_id += f"**Sticker Emoji**: `{rep.sticker.emoji}`\n"
                if rep.sticker.is_animated:
                    file_id += f"**Animated Sticker**: `{rep.sticker.is_animated}`\n"
                else:
                    file_id += "**Animated Sticker**: `False`\n"
            else:
                file_id += "**Sticker Set**: __None__\n"
                file_id += "**Sticker Emoji**: __None__"

        elif rep.video:
            file_id = f"**File ID**: `{rep.video.file_id}`\n"
            file_id += "**File Type**: `video`"

        elif rep.animation:
            file_id = f"**File ID**: `{rep.animation.file_id}`\n"
            file_id += "**File Type**: `GIF`"

        elif rep.voice:
            file_id = f"**File ID**: `{rep.voice.file_id}`\n"
            file_id += "**File Type**: `Voice Note`"

        elif rep.video_note:
            file_id = f"**File ID**: `{rep.video_note.file_id}`\n"
            file_id += "**File Type**: `Video Note`"

        elif rep.location:
            file_id = "**Location**:\n"
            file_id += f"**longitude**: `{rep.location.longitude}`\n"
            file_id += f"**latitude**: `{rep.location.latitude}`"

        elif rep.venue:
            file_id = "**Location**:\n"
            file_id += f"**longitude**: `{rep.venue.location.longitude}`\n"
            file_id += f"**latitude**: `{rep.venue.location.latitude}`\n\n"
            file_id += "**Address**:\n"
            file_id += f"**title**: `{rep.venue.title}`\n"
            file_id += f"**detailed**: `{rep.venue.address}`\n\n"

        elif rep.from_user:
            user_id = rep.from_user.id

    if user_id:
        sender_id = (
            rep.forward_from.id if rep.forward_from
            else rep.from_user.id if rep.from_user
            else rep.sender_chat.id if rep.sender_chat
            else None
        )
        user_detail = f"**User ID**: `{sender_id}`\n" if sender_id else ""
        user_detail += f"**Message ID**: `{rep.id}`"
        await message.edit(user_detail)
    elif file_id:
        sender_id = (
            rep.forward_from.id if rep.forward_from
            else rep.from_user.id if rep.from_user
            else rep.sender_chat.id if rep.sender_chat
            else None
        )
        user_detail = f"**Sender ID**: `{sender_id}`\n" if sender_id else ""
        user_detail += f"**Message ID**: `{rep.id}`\n\n"
        user_detail += file_id
        await message.edit(user_detail)

    else:
        await message.edit(f"**Chat ID**: `{message.chat.id}`")




add_command_help(
    "start",
    [
        [".alive", "Check if the bot is alive or not."],
        [".repo", "Display the repo of this userbot."],
        [".creator", "Show the creator of this userbot."],
        [".id", "Send id of what you replied to."],
        [".up `or` .uptime", "Check bot's current uptime."],
    ],
)

add_command_help(
    "restart",
    [
        [".restart", "You are retarded if you do not know what this does."],
    ],
)
