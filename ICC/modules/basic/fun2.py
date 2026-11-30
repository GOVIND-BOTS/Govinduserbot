import asyncio
from pyrogram import Client, filters
from ICC.modules.help import add_command_help

@Client.on_message(filters.command("join", ".") & filters.me)
async def join_fun(client, message):
    await message.edit_text("hello")

add_command_help("fun2", [[".join", "help"]])
