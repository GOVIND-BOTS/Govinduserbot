from pyrogram.types import InlineKeyboardButton, WebAppInfo
from pyrogram.raw.types import KeyboardButtonStyle

class Data:

    text_help_menu = (
        "**Command List & Help**\n**— Prefixes:** `.`"
        .replace(",", "")
        .replace("[", "")
        .replace("]", "")
        .replace("'", "")
    )
    reopen = [[InlineKeyboardButton("RE-OPEN", callback_data="reopen", style=KeyboardButtonStyle(bg_primary=True))]]
