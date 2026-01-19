from __future__ import annotations

from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger


def start_scheduler(bot, settings, db) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler(timezone=settings.tz)

    async def daily_reminder():
        # Placeholder: for MVP, you can send reminders to active users.
        async with await db.connect() as conn:
            async with conn.execute("SELECT tg_id FROM users") as cursor:
                rows = await cursor.fetchall()
        for row in rows:
            try:
                await bot.send_message(row["tg_id"], "Пора на короткий урок по таджикскому!")
            except Exception:
                continue

    scheduler.add_job(
        daily_reminder,
        CronTrigger(hour=19, minute=0),
        id="daily_reminder",
        replace_existing=True,
    )

    scheduler.start()
    return scheduler
