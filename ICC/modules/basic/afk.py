import asyncio
from datetime import datetime

import humanize
from pyrogram import Client, filters
from pyrogram.types import Message

from ICC.helper.PyroHelpers import GetChatID, ReplyCheck
from ICC.modules.help import add_command_help


AFK = False
AFK_REASON = ""
AFK_TIME = None
USERS = {}
GROUPS = {}


def _away_for():
    if not AFK_TIME:
        return "unknown"
    return humanize.naturaldelta(datetime.now() - AFK_TIME)


@Client.on_message(
    ((filters.group & filters.mentioned) | filters.private)
    & ~filters.me
    & ~filters.service,
    group=3,
)
async def collect_afk_messages(client: Client, message: Message):
    if not AFK or not message.chat:
        return

    is_group = message.chat.type in ("group", "supergroup")
    counts = GROUPS if is_group else USERS
    chat_id = GetChatID(message)
    count = counts.get(chat_id, 0) + 1
    counts[chat_id] = count

    # Notify once, then at most once every five messages; stop after 50.
    if count == 1:
        text = (
            "This is an automated AFK reply.\n"
            f"I am currently away.\nLast seen: {_away_for()} ago.\n"
            f"Reason: {AFK_REASON or 'Not specified'}"
        )
    elif count <= 50 and count % 5 == 0:
        text = (
            "I am still away.\n"
            f"Last seen: {_away_for()} ago.\n"
            f"Reason: {AFK_REASON or 'Not specified'}"
        )
    else:
        return

    try:
        await client.send_message(
            chat_id=chat_id,
            text=text,
            reply_to_message_id=ReplyCheck(message),
        )
    except Exception as exc:
        print(f"AFK reply failed in {chat_id}: {type(exc).__name__}: {exc}")


@Client.on_message(filters.command("afk", ".") & filters.me, group=3)
async def afk_set(client: Client, message: Message):
    global AFK_REASON, AFK, AFK_TIME, USERS, GROUPS

    AFK_REASON = " ".join(message.command[1:]).strip()
    AFK = True
    AFK_TIME = datetime.now()
    USERS = {}
    GROUPS = {}
    try:
        await message.delete()
    except Exception:
        pass


@Client.on_message(filters.command("afk", "!") & filters.me, group=3)
async def afk_unset_command(client: Client, message: Message):
    global AFK, AFK_TIME, AFK_REASON, USERS, GROUPS

    if AFK:
        total = sum(USERS.values()) + sum(GROUPS.values())
        chats = len(USERS) + len(GROUPS)
        await message.edit(
            f"AFK disabled. You received {total} messages from {chats} chats "
            f"while away for {_away_for()}."
        )
        AFK = False
        AFK_TIME = None
        AFK_REASON = ""
        USERS = {}
        GROUPS = {}
        await asyncio.sleep(5)

    try:
        await message.delete()
    except Exception:
        pass


@Client.on_message(
    filters.me
    & ~filters.service
    & ~filters.command("afk", [".", "!"]),
    group=4,
)
async def auto_afk_unset(client: Client, message: Message):
    global AFK, AFK_TIME, AFK_REASON, USERS, GROUPS

    if not AFK:
        return

    away_for = _away_for()
    total = sum(USERS.values()) + sum(GROUPS.values())
    chats = len(USERS) + len(GROUPS)
    try:
        reply = await message.reply_text(
            f"AFK disabled. You were away for {away_for} and received "
            f"{total} messages from {chats} chats."
        )
    except Exception as exc:
        print(f"AFK auto-unset notice failed: {type(exc).__name__}: {exc}")
        reply = None

    AFK = False
    AFK_TIME = None
    AFK_REASON = ""
    USERS = {}
    GROUPS = {}

    if reply:
        await asyncio.sleep(5)
        try:
            await reply.delete()
        except Exception:
            pass


add_command_help(
    "afk",
    [
        [".afk [reason]", "Enable AFK mode with an optional reason."],
        ["!afk", "Disable AFK mode and show messages received while away."],
    ],
)
