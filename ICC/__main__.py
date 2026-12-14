import asyncio
import importlib
from pyrogram import Client, idle
from ICC.helper import join
from ICC.modules import ALL_MODULES
from ICC import clients, app, ids

async def start_bot():
    await app.start()
    print("LOG: Founded Bot token Booting..")
    failed_modules = []
    for all_module in ALL_MODULES:
        try:
            importlib.import_module("ICC.modules" + all_module)
            print(f"Successfully Imported {all_module} 💥")
        except Exception as exc:
            failed_modules.append((all_module, type(exc).__name__, str(exc)))
            print(f"MODULE IMPORT FAILED: {all_module} | {type(exc).__name__}: {exc}")
    if failed_modules:
        print(f"WARNING: {len(failed_modules)} module(s) failed to load. See errors above.")
    for cli in clients:
        try:
            await cli.start()
            ex = await cli.get_me()
            await join(cli)
            print(f"Started {ex.first_name} 🔥")
            ids.append(ex.id)
        except Exception as e:
            print(f"{e}")
    await idle()

loop = asyncio.get_event_loop()
loop.run_until_complete(start_bot())
