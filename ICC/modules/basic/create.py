from pyrogram import Client, filters
from pyrogram.types import Message

from ICC.modules.help import add_command_help


@Client.on_message(filters.command("create", ".") & filters.me)
async def create(client: Client, message: Message):
    if len(message.command) < 3:
        return await message.edit_text("Usage: `.create gc <group name>` or `.create ch <channel name>`")

    group_type = message.command[1].lower()
    if group_type not in ("gc", "ch"):
        return await message.edit_text("Choose `gc` for a group or `ch` for a channel.")

    group_name = " ".join(message.command[2:]).strip()
    if not group_name:
        return await message.edit_text("Please provide a group or channel name.")

    status = await message.edit_text("Creating...")
    description = "Welcome To My " + ("Group" if group_type == "gc" else "Channel")
    try:
        if group_type == "gc":
            created = await client.create_supergroup(group_name, description)
            kind = "Telegram Group"
        else:
            created = await client.create_channel(group_name, description)
            kind = "Telegram Channel"

        chat = await client.get_chat(created.id)
        invite_link = chat.invite_link
        if not invite_link:
            invite_link = await client.export_chat_invite_link(chat.id)

        await status.edit(
            f"**Successfully created {kind}: [{group_name}]({invite_link})**",
            disable_web_page_preview=True,
        )
    except Exception as exc:
        await status.edit(f"**Create failed:** `{str(exc)[:350]}`")


add_command_help(
    "create",
    [
        [".create ch <name>", "Create a Telegram channel."],
        [".create gc <name>", "Create a Telegram supergroup."],
    ],
)
