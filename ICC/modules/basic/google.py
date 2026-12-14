import asyncio

import requests
from bs4 import BeautifulSoup
from googlesearch import search
from pyrogram import Client, filters
from pyrogram.types import Message

from ICC.helper.basic import edit_or_reply
from ICC.modules.help import add_command_help


def googlesearch(query):
    results = {}
    urls = search(query, num_results=8, sleep_interval=1, timeout=8)
    for index, url in enumerate(urls, start=1):
        try:
            response = requests.get(
                str(url),
                timeout=8,
                headers={"User-Agent": "Mozilla/5.0 ICC-Userbot/1.0"},
            )
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            title = soup.title.get_text(" ", strip=True) if soup.title else str(url)
            description = ""
            for meta in soup.find_all("meta"):
                if meta.get("name", "").lower() in ("description", "og:description"):
                    description = meta.get("content", "").strip()
                    if description:
                        break
            results[index] = {
                "title": title,
                "metadata": description,
                "url": str(url),
            }
        except requests.RequestException:
            continue
    return results


@Client.on_message(filters.command(["gs", "google"], ".") & filters.me)
async def gs(client: Client, message: Message):
    query = message.text.split(None, 1)[1].strip() if len(message.command) > 1 else ""
    if not query and message.reply_to_message:
        query = message.reply_to_message.text or message.reply_to_message.caption or ""
    if not query:
        return await message.edit("Usage: `.google <search query>`")
    status = await edit_or_reply(message, "`Searching the web...`")
    try:
        results = await asyncio.to_thread(googlesearch, query)
        if not results:
            return await status.edit("No search results could be retrieved. Try another query.")
        lines = []
        for item in results.values():
            title = item["title"] or item["url"]
            description = item["metadata"]
            line = f"[{title}]({item['url']})"
            if description:
                line += f"\n{description}"
            lines.append(line)
        output = "\n\n".join(lines)
        await status.edit(output[:3900], disable_web_page_preview=True)
    except Exception as exc:
        await status.edit(f"Google search failed: `{type(exc).__name__}: {str(exc)[:250]}`")


add_command_help(
    "google",
    [
        ["google", "Search the web and show page titles and descriptions."],
        ["gs", "Alias for .google."],
    ],
)
