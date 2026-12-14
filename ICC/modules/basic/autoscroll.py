from pyrogram import filters, Client
from pyrogram.types import Message

from ICC.modules.help import add_command_help


AUTO_READ_CHATS = set()


@Client.on_message(filters.incoming & ~filters.service, group=10)
async def auto_read(bot: Client, message: Message):
    if message.chat and message.chat.id in AUTO_READ_CHATS:
        await bot.read_history(message.chat.id)


@Client.on_message(filters.command("autoscroll", ".") & filters.me)
async def add_to_auto_read(bot: Client, message: Message):
    chat_id = message.chat.id
    if chat_id in AUTO_READ_CHATS:
        AUTO_READ_CHATS.discard(chat_id)
        await message.edit("Autoscroll deactivated.")
    else:
        AUTO_READ_CHATS.add(chat_id)
        await message.edit("Autoscroll activated.")


add_command_help(
    "autoscroll",
    [
        [
            ".autoscroll",
            "Toggle automatic read receipts for the current chat.",
        ],
    ],
)
