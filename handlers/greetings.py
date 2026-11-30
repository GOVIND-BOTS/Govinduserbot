import random

from pyrogram import Client, filters
from pyrogram.types import Message

from helpers.basic import edit_or_reply
from handlers.help import add_command_help


BABY_ART = """..... (¯`v´¯)♥️
.......•.¸.•´
....¸.•´  🅷🅸
... (   BABYy
☻/
/▌✿🌷✿
/ \\     \\|/"""

GOOD_NIGHT_ART = """🌙.     *       ☄️
🌟   .  *       .
                       *   .      🛰     .        ✨      *
  .     *   SLEEP WELL        🚀
      .              . . SWEET DREAMS 🌙
. *       🌏 GOOD NIGHT         *
                     🌙.     *       ☄️
🌟   .  *       ."""

GOOD_MORNING_ART = """G🌷o🍃o🌷D
M🍃o🌷r🍃N🌷i🍃N🌷g

No matter how good or
bad your life is,
wake up each morning
and be thankful.
You still have a new day.

🌞
╱◥████◣
│田│▓ ∩ │◥███◣
╱◥◣ ◥████◣田∩田│
│╱◥█◣║∩∩∩ 田∩田│
║◥███◣∩田∩ 田∩田│
│∩│ ▓ ║∩田│║▓田▓
🌹🌷🌹🌷🌹🍃🌷🌹🌷🌹"""

THANKS_ART = """.......🦋🦋........🦋🦋
...🦋.........🦋🦋.......🦋
...🦋............💙..........🦋
.....🦋🅣🅗🅐🅝🅚🅢 🦋
....... 🦋.................🦋
..............🦋......🦋
...................💙"""

MORNING_MESSAGES = [
    "🌞 Good morning! May your day be full of peace, smiles and success.",
    "🌷 Wake up with gratitude. A fresh day brings fresh opportunities.",
    "☀️ Sending warm wishes for a bright and beautiful morning!",
]
NOON_MESSAGES = [
    "🌤️ Good afternoon! Take a little break and keep smiling.",
    "🌻 May the rest of your day be productive and peaceful.",
    "☕ A little positivity can make the whole afternoon better!",
]
NIGHT_MESSAGES = [
    "🌙 Good night! Leave your worries behind and sleep peacefully.",
    "✨ Sweet dreams. Tomorrow is another chance to shine.",
    "🌌 Rest well and wake up with a happy heart.",
]

@Client.on_message(filters.me & filters.command("baby", ["."]))
async def baby(client: Client, message: Message):
    await edit_or_reply(message, BABY_ART)

@Client.on_message(filters.me & filters.command("hbd", ["."]))
async def birthday(client: Client, message: Message):
    name = message.text.split(maxsplit=1)[1] if len(message.command) > 1 else ""
    art = """🎂🎉 HAPPY BIRTHDAY 🎉🎂
╔════════════════════╗
       ♥️ HAPPY BIRTHDAY ♥️
       🎈🎁🎂🎁🎈
   Wishing you joy and success!
       STAY BLESSED 🌹
╚════════════════════╝"""
    if name:
        art = f"♥️ {name.strip()} ♥️\n\n{art}"
    await edit_or_reply(message, art)

@Client.on_message(filters.me & filters.command("thanks", ["."]))
async def thanks(client: Client, message: Message):
    await edit_or_reply(message, THANKS_ART)

@Client.on_message(filters.me & filters.command("gm", ["."]))
async def good_morning(client: Client, message: Message):
    await edit_or_reply(message, random.choice(MORNING_MESSAGES))

@Client.on_message(filters.me & filters.command("gnoon", ["."]))
async def good_afternoon(client: Client, message: Message):
    await edit_or_reply(message, random.choice(NOON_MESSAGES))

@Client.on_message(filters.me & filters.command("gn", ["."]))
async def good_night(client: Client, message: Message):
    await edit_or_reply(message, random.choice(NIGHT_MESSAGES))

@Client.on_message(filters.me & filters.command("gmg", ["."]))
async def morning_art_one(client: Client, message: Message):
    await edit_or_reply(message, "｡♥｡･ﾟ♡ﾟ･｡♥｡･｡･｡･｡♥｡･｡♥｡･ﾟ♡ﾟ･\n╱╱╱╱╱╱╱╭╮╱╱╱╱╱╱╱╱╱╱╭╮\n╭━┳━┳━┳╯┃╭━━┳━┳┳┳━┳╋╋━┳┳━╮\n┃╋┃╋┃╋┃╋┃┃┃┃┃╋┃╭┫┃┃┃┃┃┃┃╋┃\n┣╮┣━┻━┻━╯╰┻┻┻━┻╯╰┻━┻┻┻━╋╮┃\n╰━╯╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╰━╯")

@Client.on_message(filters.me & filters.command("gmg2", ["."]))
async def morning_art_two(client: Client, message: Message):
    await edit_or_reply(message, "♛┈⛧┈┈•༶🦋⋇⋆✦⋆⋇🦋༶•┈┈⛧┈♛\n╱╱✨╱╱✨╱╱✨╱╱✨╱╱✨╱╱✨\n╔══╗────╔╗──────────╔╗\n║╔═╬═╦═╦╝║╔══╦═╦╦╦═╦╬╬═╦╦═╗\n║╚╗║╬║╬║╬║║║║║╬║╔╣║║║║║║║╬║\n╚══╩═╩═╩═╝╚╩╩╩═╩╝╚╩═╩╩╩═╬╗║\n────────────────────────╚═╝")

@Client.on_message(filters.me & filters.command("gmg3", ["."]))
async def morning_art_three(client: Client, message: Message):
    await edit_or_reply(message, GOOD_MORNING_ART)

@Client.on_message(filters.me & filters.command("gnt", ["."]))
async def night_art_one(client: Client, message: Message):
    await edit_or_reply(message, "｡♥｡･ﾟ♡ﾟ･｡♥｡･｡･｡･｡♥｡･\n╱╱╱╱╱╱╱╭╮╱╱╱╭╮╱╭╮╭╮\n╭━┳━┳━┳╯┃╭━┳╋╋━┫╰┫╰╮\n┃╋┃╋┃╋┃╋┃┃┃┃┃┃╋┃┃┃╭┫\n┣╮┣━┻━┻━╯╰┻━┻╋╮┣┻┻━╯\n╰━╯╱╱╱╱╱╱╱╱╱╱╰━╯")

@Client.on_message(filters.me & filters.command("gnt2", ["."]))
async def night_art_two(client: Client, message: Message):
    await edit_or_reply(message, "♛┈⛧┈┈•༶🦋⋇⋆✦⋆⋇🦋༶•┈┈⛧┈♛\n╱╱✨╱╱✨╱╱✨╱╱✨╱╱✨╱╱✨\n╔══╗────╔╗╔═╦╦╗─╔╗╔╗\n║╔═╬═╦═╦╝║║║║╠╬═╣╚╣╚╗\n║╚╗║╬║╬║╬║║║║║║╬║║║╔╣\n╚══╩═╩═╩═╝╚╩═╩╬╗╠╩╩═╝\n──────────────╚═╝")

@Client.on_message(filters.me & filters.command("gnt3", ["."]))
async def night_art_three(client: Client, message: Message):
    await edit_or_reply(message, GOOD_NIGHT_ART)

@Client.on_message(filters.me & filters.command("hi", ["."]))
async def hi_art(client: Client, message: Message):
    emoji = message.text.split(maxsplit=1)[1].strip() if len(message.command) > 1 else "🌺"
    emoji = emoji[:4]
    await edit_or_reply(message, f"{emoji}✨✨{emoji}✨{emoji}{emoji}{emoji}\n{emoji}✨✨{emoji}✨✨{emoji}✨\n{emoji}{emoji}{emoji}{emoji}✨✨{emoji}✨\n{emoji}✨✨{emoji}✨✨{emoji}✨\n{emoji}✨✨{emoji}✨{emoji}{emoji}{emoji}\n☁☁☁☁☁☁☁☁")

@Client.on_message(filters.me & filters.command("cheer", ["."]))
async def cheer(client: Client, message: Message):
    await edit_or_reply(message, "💐💐😉😊💐💐\n☕ Cheer Up  🍵\n🍂 ✨ )) ✨  🍂\n🍂┃ (( * ┣┓ 🍂\n🍂┃*💗 ┣┛ 🍂\n🍂┗━━┛  🍂🎂 For YOU  🍰\n💐💐😌😚💐💐")

@Client.on_message(filters.me & filters.command("getwell", ["."]))
async def get_well(client: Client, message: Message):
    await edit_or_reply(message, "🌹🌹🌹🌹🌹🌹🌹🌹\n🌹😷😢😓😷😢💨🌹\n🌹💝💉🍵💊💐💝🌹\n🌹 Get Better Soon! 🌹\n🌹🌹🌹🌹🌹🌹🌹🌹")

@Client.on_message(filters.me & filters.command("luck", ["."]))
async def luck(client: Client, message: Message):
    await edit_or_reply(message, "💚~🍀🍀🍀🍀🍀\n🍀╔╗╔╗╔╗╦╗✨🍀\n🍀║╦║║║║║║👍🍀\n🍀╚╝╚╝╚╝╩╝。 🍀\n🍀・・ⓁⓊⒸⓀ🍀\n🍀🍀🍀 to you💚")

@Client.on_message(filters.me & filters.command("sprinkle", ["."]))
async def sprinkle(client: Client, message: Message):
    await edit_or_reply(message, "✨.•*¨*.¸.•*¨*.¸¸.•*¨*• ƸӜƷ\n🌸🌺🌸🌺🌸🌺🌸🌺\n Sprinkled with love❤\n🌷🌻🌷🌻🌷🌻🌷🌻\n¨*.¸.•*¨*. ¸.•*¨*.¸¸.•*¨`*•.✨\n🌹🍀🌹🍀🌹🍀🌹🍀")

add_command_help(
    "greetings",
    [
        [".baby", "Send a cute baby greeting art."],
        [".hbd <name>", "Send a birthday greeting."],
        [".thanks", "Send a thank-you art."],
        [".gm", "Send a random good morning message."],
        [".gnoon", "Send a random good afternoon message."],
        [".gn", "Send a random good night message."],
        [".gmg / .gmg2 / .gmg3", "Send good morning text art."],
        [".gnt / .gnt2 / .gnt3", "Send good night text art."],
        [".hi <emoji>", "Create a HI art using an emoji."],
        [".cheer", "Send a cheer-up art."],
        [".getwell", "Send a get-well-soon art."],
        [".luck", "Send a good-luck art."],
        [".sprinkle", "Send a love and flower art."],
    ],
)
