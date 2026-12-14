import os
import tempfile

from pyrogram import Client, filters
from pyrogram.types import Message
from py_trans import Async_PyTranslator

from ICC.helper.utility import get_arg
from ICC.modules.help import add_command_help


SUPPORTED_ENGINES = {"google", "deepl", "yandex", "bing"}


@Client.on_message(filters.command(["tr", "translate"], ".") & filters.me)
async def pytrans_tr(client: Client, message: Message):
    args = get_arg(message).strip()
    reply = message.reply_to_message
    source_text = ""
    engine = "google"

    if reply:
        source_text = (reply.text or reply.caption or "").strip()
        if not source_text:
            return await message.edit_text("Reply to a message that contains text.")
        if not args:
            return await message.edit_text("Usage: `.tr <language> [engine]` (reply to text)")
        parts = args.split()
        if len(parts) > 2:
            return await message.edit_text("Usage: `.tr <language> [engine]`")
        destination = parts[0]
        if len(parts) == 2:
            engine = parts[1].lower()
    else:
        parts = args.split(None, 2)
        if len(parts) < 2:
            return await message.edit_text(
                "Usage: `.tr <language> <text>` or `.tr <language> <engine> <text>`"
            )
        destination = parts[0]
        if len(parts) == 3 and parts[1].lower() in SUPPORTED_ENGINES:
            engine = parts[1].lower()
            source_text = parts[2].strip()
        else:
            source_text = " ".join(parts[1:]).strip()

    if engine not in SUPPORTED_ENGINES:
        return await message.edit_text(
            "Unsupported engine. Supported: google, deepl, yandex, bing."
        )
    if not source_text:
        return await message.edit_text("Please provide text to translate.")

    status = await message.edit_text("Translating...")
    try:
        translator = Async_PyTranslator(provider=engine)
        result = await translator.translate(source_text, destination)
        if result.get("status") != "success":
            detail = result.get("message") or result.get("error") or "Translation failed."
            return await status.edit_text(f"Translation failed: {str(detail)[:250]}")

        translated = str(result.get("translation", "")).strip()
        if not translated:
            return await status.edit_text("The translation service returned an empty result.")

        output = (
            f"**Translation engine:** {result.get('engine', engine)}\n"
            f"**Language:** {result.get('dest_lang', destination)}\n\n"
            f"{translated}"
        )
        if len(output) <= 3900:
            return await status.edit_text(output)

        with tempfile.TemporaryDirectory(prefix="icc_translate_") as folder:
            file_path = os.path.join(folder, "translated.txt")
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(output)
            await client.send_document(
                message.chat.id,
                file_path,
                caption="Translated text",
                reply_to_message_id=message.reply_to_message.id if message.reply_to_message else None,
            )
        await status.delete()
    except Exception as exc:
        await status.edit_text(f"Translation error: {str(exc)[:300]}")


add_command_help(
    "translate",
    [
        [".tr <language> <text>", "Translate text using Google Translate."],
        [".tr <language> [engine] (reply)", "Translate a replied text message."],
    ],
)
