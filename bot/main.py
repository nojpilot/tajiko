import asyncio

from aiogram import Bot, Dispatcher

from bot import context
from bot.config import load_settings
from bot.db import Database, ensure_db_path_exists
from bot.handlers import routers
from bot.services.scheduler import start_scheduler


async def main() -> None:
    settings = load_settings()
    db = Database(settings.database_url)
    await ensure_db_path_exists(settings.database_url)
    await db.init()

    context.settings = settings
    context.db = db

    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()

    for router in routers:
        dp.include_router(router)

    scheduler = start_scheduler(bot, settings, db)

    try:
        await dp.start_polling(bot)
    finally:
        scheduler.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
