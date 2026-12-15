import time
from datetime import datetime

from pyrogram import Client, filters

from config import (
    API_ID, API_HASH, SUDO_USERS, OWNER_ID, BOT_TOKEN,
    STRING_SESSION1, STRING_SESSION2, STRING_SESSION3, STRING_SESSION4,
    STRING_SESSION5, STRING_SESSION6, STRING_SESSION7, STRING_SESSION8,
    STRING_SESSION9, STRING_SESSION10,
)

StartTime = time.time()
START_TIME = datetime.now()
CMD_HELP = {}
SUDO_USER = SUDO_USERS

# Let permanent and configured SUDO users use every command handler
# that normally accepts the logged-in account through filters.me.
# Applied before plugin/module handlers are registered.
filters.me = filters.me | filters.user(SUDO_USERS)

# Owner-restricted command handlers also accept configured SUDO users.
_original_user_filter = filters.user
def _sudo_aware_user_filter(users):
    base_filter = _original_user_filter(users)
    if users == OWNER_ID:
        return base_filter | _original_user_filter(SUDO_USERS)
    return base_filter

filters.user = _sudo_aware_user_filter
clients = []
ids = []

if OWNER_ID and OWNER_ID not in SUDO_USERS:
    SUDO_USERS.append(OWNER_ID)

# Log presence only; never print API hashes, bot tokens, or session strings.
_required_config = {
    "API_ID": bool(API_ID),
    "API_HASH": bool(API_HASH),
    "BOT_TOKEN": bool(BOT_TOKEN),
}
print(
    "[CONFIG CHECK] "
    + " | ".join(
        f"{name}={'OK' if is_set else 'MISSING/EMPTY'}"
        for name, is_set in _required_config.items()
    )
)

_missing_config = [name for name, is_set in _required_config.items() if not is_set]
if _missing_config:
    raise RuntimeError(
        "Missing/empty Railway environment variable(s): "
        + ", ".join(_missing_config)
        + ". Add them to the active Railway service/environment and redeploy."
    )

app = Client(
    name="app",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    plugins={"root": "ICC/modules/bot"},
    in_memory=True,
    sleep_threshold=120,
)

SESSION_STRINGS = [
    ("one", STRING_SESSION1), ("two", STRING_SESSION2),
    ("three", STRING_SESSION3), ("four", STRING_SESSION4),
    ("five", STRING_SESSION5), ("six", STRING_SESSION6),
    ("seven", STRING_SESSION7), ("eight", STRING_SESSION8),
    ("nine", STRING_SESSION9), ("ten", STRING_SESSION10),
]

for name, session_string in SESSION_STRINGS:
    if session_string:
        clients.append(Client(
            name=name,
            api_id=API_ID,
            api_hash=API_HASH,
            session_string=session_string,
            plugins={"root": "ICC/modules"},
            sleep_threshold=120,
        ))
        print(f"User client configured: {name}")
