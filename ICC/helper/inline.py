from math import ceil
from traceback import format_exc

from pyrogram.errors import MessageNotModified
from pyrogram.raw.types import KeyboardButtonStyle
from pyrogram.types import (
    InlineKeyboardButton,
    InlineQueryResultArticle,
    InputTextMessageContent,
)

from ICC import ids as list_users

looters = None


def paginate_help(page_number, loaded_modules, prefix):
    number_of_rows = 5
    number_of_cols = 3
    global looters
    helpable_modules = sorted(p for p in loaded_modules if not p.startswith("_"))
    modules = [
        InlineKeyboardButton(
            text=str(name),
            callback_data=f"ub_modul_{name}",
            style=KeyboardButtonStyle(bg_primary=True),
        )
        for name in helpable_modules
    ]
    rows = [
        modules[index:index + number_of_cols]
        for index in range(0, len(modules), number_of_cols)
    ]
    total_pages = max(1, ceil(len(rows) / number_of_rows))
    page = int(page_number) % total_pages
    looters = page
    visible = rows[page * number_of_rows:(page + 1) * number_of_rows]

    navigation = []
    if total_pages > 1 and page > 0:
        navigation.append(InlineKeyboardButton(
            text="‹", callback_data=f"{prefix}_prev({page})",
            style=KeyboardButtonStyle(bg_primary=True),
        ))
    navigation.append(InlineKeyboardButton(
        text="CLOSE", callback_data="close_help",
        style=KeyboardButtonStyle(bg_danger=True),
    ))
    if total_pages > 1 and page + 1 < total_pages:
        navigation.append(InlineKeyboardButton(
            text="›", callback_data=f"{prefix}_next({page})",
            style=KeyboardButtonStyle(bg_primary=True),
        ))
    visible.append(navigation)
    return visible

def cb_wrapper(func):
    async def wrapper(client, cb):
        users = list_users
        if cb.from_user.id not in users:
            await cb.answer(
                "Kya Hai? Kaam kar apna!",
                cache_time=0,
                show_alert=True,
            )
        else:
            try:
                await func(client, cb)
            except MessageNotModified:
                await cb.answer("🤔🧐")
            except Exception:
                print(format_exc())
                await cb.answer(
                    f"Oh No, SomeThing Isn't Right. Please Check Logs!",
                    cache_time=0,
                    show_alert=True,
                )

    return wrapper


def inline_wrapper(func):
    async def wrapper(client, inline_query):
        users = list_users
        if inline_query.from_user.id not in users:
            await client.answer_inline_query(
                inline_query.id,
                cache_time=1,
                results=[
                    (
                        InlineQueryResultArticle(
                            title="Sorry, Friend You Can't Use Me!",
                            input_message_content=InputTextMessageContent(
                                "You cannot access this Bot"
                            ),
                        )
                    )
                ],
            )
        else:
            await func(client, inline_query)

    return wrapper
