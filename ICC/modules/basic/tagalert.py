import asyncio
from html import escape

from pyrogram import Client, enums, filters
from pyrogram.types import Message

from config import LOG_GROUP
from ICC.modules.help import add_command_help


enabled_chats = set()


@Client.on_message(filters.command("tagalert", ".") & filters.me)
async def set_tag_alert(client: Client, message: Message):
    action = message.command[1].lower() if len(message.command) > 1 else ""
    if action == "on":
        if not LOG_GROUP:
            return await message.edit("Set LOG_GROUP on the server before enabling tag alerts.")
        enabled_chats.add(message.chat.id)
        return await message.edit("**Tag alert activated for this chat.**")
    if action == "off":
        enabled_chats.discard(message.chat.id)
        return await message.edit("**Tag alert deactivated for this chat.**")
    return await message.edit("Usage: `.tagalert on` or `.tagalert off`")


@Client.on_message(filters.group & filters.mentioned & filters.incoming)
async def log_tagged_messages(client: Client, message: Message):
    if message.chat.id not in enabled_chats or not LOG_GROUP:
        return
    sender = message.from_user
    sender_text = sender.mention if sender else escape(
        message.sender_chat.title if message.sender_chat else "Unknown sender"
    )
    group_name = escape(message.chat.title or "Group")
    link = message.link or ""
    body = escape(message.text or message.caption or "[Media message]")
    result = (
        "<b>📨 #TAGS #MESSAGE</b>\n"
        f"<b>Sender:</b> {sender_text}\n"
        f"<b>Group:</b> {group_name}\n"
        f"<b>Message:</b> <code>{body[:2500]}</code>"
    )
    if link:
        result += f"\n<a href=\"{escape(link, quote=True)}\">Open message</a>"
    await asyncio.sleep(0.5)
    await client.send_message(
        LOG_GROUP,
        result,
        parse_mode=enums.ParseMode.HTML,
        disable_web_page_preview=True,
    )


add_command_help(
    "tagalert",
    [["tagalert on/off", "Enable or disable tag alerts for this chat (requires LOG_GROUP)."]],
)
