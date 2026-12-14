import os

from pyrogram import Client, filters
from pyrogram.types import Message

from ICC.helper.basic import get_text, get_user
from ICC.modules.help import add_command_help


OWNER = os.environ.get("OWNER", "").strip()
BIO = os.environ.get("BIO", "404 : Bio Lost")


@Client.on_message(filters.command("clone", ".") & filters.me)
async def clone(client: Client, message: Message):
    target, _ = get_user(message, get_text(message))
    if not target:
        return await message.edit_text("Usage: `.clone <username/user ID>` or reply to a user's message.")

    status = await message.edit_text("Cloning profile…")
    photo_path = None
    try:
        user = await client.get_users(target)
        if not user:
            return await status.edit_text("User not found.")
        if not user.photo:
            return await status.edit_text("That user does not have a profile photo to copy.")

        chat = await client.get_chat(user.id)
        photo_path = await client.download_media(user.photo.big_file_id)
        if not photo_path or not os.path.isfile(photo_path):
            raise RuntimeError("Could not download the profile photo.")

        await client.set_profile_photo(photo=photo_path)
        await client.update_profile(
            first_name=user.first_name or "User",
            bio=getattr(chat, "bio", None) or "",
        )
        await status.edit_text(f"Profile updated to {user.first_name or 'User'}.")
    except Exception as exc:
        await status.edit_text(f"Clone failed: {type(exc).__name__}: {str(exc)[:250]}")
    finally:
        if photo_path and os.path.isfile(photo_path):
            try:
                os.remove(photo_path)
            except OSError:
                pass


@Client.on_message(filters.command("revert", ".") & filters.me)
async def revert(client: Client, message: Message):
    status = await message.edit_text("Restoring profile…")
    try:
        me = await client.get_me()
        first_name = OWNER or me.first_name or "User"
        await client.update_profile(first_name=first_name, bio=BIO)
        photos = [photo async for photo in client.get_chat_photos("me")]
        if photos:
            await client.delete_profile_photos(photos[0].file_id)
        await status.edit_text("Profile restored.")
    except Exception as exc:
        await status.edit_text(f"Revert failed: {type(exc).__name__}: {str(exc)[:250]}")


add_command_help(
    "clone",
    [
        ["clone <username/user ID>", "Copy a user's public profile name, bio and profile photo."],
        ["revert", "Restore the configured owner name and default bio."],
    ],
)
