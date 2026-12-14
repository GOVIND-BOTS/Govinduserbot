import asyncio

from pyrogram import filters, Client
from pyrogram.types import Message

from ICC import SUDO_USER
from ICC.helper.PyroHelpers import ReplyCheck
from ICC.modules.help import add_command_help


@Client.on_message(
    filters.command(["m", "music"], ".") & (filters.me | filters.user(SUDO_USER))
)
async def send_music(bot: Client, message: Message):
    song_name = " ".join(message.command[1:]).strip()
    if not song_name and message.reply_to_message:
        song_name = (
            message.reply_to_message.text
            or message.reply_to_message.caption
            or ""
        ).strip()
    if not song_name:
        return await message.edit_text(
            "Give a song name or reply to a message containing a song title."
        )

    status = await message.edit_text("Searching for the song…")
    saved_message_id = None
    succeeded = False
    try:
        results = await bot.get_inline_bot_results("deezermusicbot", song_name)
        if not results or not results.results:
            return await status.edit_text("No song result was returned. Try another title.")

        sent = await bot.send_inline_bot_result(
            chat_id="me",
            query_id=results.query_id,
            result_id=results.results[0].id,
        )
        updates = getattr(sent, "updates", None) or []
        new_message = next(
            (
                getattr(update, "message", None)
                for update in updates
                if getattr(update, "message", None) is not None
            ),
            None,
        )
        if new_message is None:
            raise RuntimeError("The inline music bot did not return a Saved Messages item.")

        saved_message_id = new_message.id
        saved = await bot.get_messages("me", saved_message_id)
        if not saved or not saved.audio:
            raise RuntimeError("The selected result does not contain an audio file.")

        await bot.send_audio(
            chat_id=message.chat.id,
            audio=saved.audio.file_id,
            reply_to_message_id=ReplyCheck(message),
        )
        await status.delete()
        succeeded = True
    except Exception as exc:
        await status.edit_text(
            f"Music search failed: {type(exc).__name__}: {str(exc)[:250]}"
        )
    finally:
        if saved_message_id is not None:
            try:
                await bot.delete_messages("me", saved_message_id)
            except Exception:
                pass
        if succeeded:
            try:
                await message.delete()
            except Exception:
                pass


add_command_help("music", [[
    ".m <song name> or .music <song name>",
    "Search for a song and send the returned audio.",
]])
