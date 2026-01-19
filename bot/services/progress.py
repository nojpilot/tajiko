from __future__ import annotations

from datetime import datetime, date

from bot.services import content_loader


async def get_or_create_user(db, tg_id: int, username: str | None, timezone: str) -> dict:
    async with db.execute(
        "SELECT id, tg_id, username, level, timezone FROM users WHERE tg_id = ?",
        (tg_id,),
    ) as cursor:
        row = await cursor.fetchone()

    if row:
        return dict(row)

    await db.execute(
        "INSERT INTO users (tg_id, username, timezone) VALUES (?, ?, ?)",
        (tg_id, username, timezone),
    )
    await db.commit()

    async with db.execute(
        "SELECT id, tg_id, username, level, timezone FROM users WHERE tg_id = ?",
        (tg_id,),
    ) as cursor:
        row = await cursor.fetchone()
    return dict(row)


async def get_user_by_tg_id(db, tg_id: int) -> dict | None:
    async with db.execute(
        "SELECT id, tg_id, username, level, timezone FROM users WHERE tg_id = ?",
        (tg_id,),
    ) as cursor:
        row = await cursor.fetchone()
    return dict(row) if row else None


async def get_next_lesson_id(db, user_id: int, level: str) -> str | None:
    lesson_ids = list(content_loader.iter_lesson_ids(level))
    if not lesson_ids:
        return None

    async with db.execute(
        "SELECT lesson_id FROM progress WHERE user_id = ? AND status = 'completed'",
        (user_id,),
    ) as cursor:
        rows = await cursor.fetchall()
    completed = {row["lesson_id"] for row in rows}

    for lesson_id in lesson_ids:
        if lesson_id not in completed:
            return lesson_id
    return None


async def mark_lesson_complete(db, user_id: int, lesson_id: str, score: float) -> None:
    await db.execute(
        """
        INSERT INTO progress (user_id, lesson_id, status, score, updated_at)
        VALUES (?, ?, 'completed', ?, ?)
        ON CONFLICT(user_id, lesson_id) DO UPDATE SET
            status='completed',
            score=excluded.score,
            updated_at=excluded.updated_at
        """,
        (user_id, lesson_id, score, datetime.utcnow().isoformat()),
    )
    await db.commit()


async def touch_activity(db, user_id: int) -> None:
    today = date.today().isoformat()
    async with db.execute(
        "SELECT current, best, last_active FROM streaks WHERE user_id = ?",
        (user_id,),
    ) as cursor:
        row = await cursor.fetchone()

    if row is None:
        await db.execute(
            "INSERT INTO streaks (user_id, current, best, last_active) VALUES (?, 1, 1, ?)",
            (user_id, today),
        )
        await db.commit()
        return

    last_active = row["last_active"]
    current = row["current"] or 0
    best = row["best"] or 0

    if last_active == today:
        return

    yesterday = (date.today().toordinal() - 1)
    is_continuation = False
    if last_active:
        try:
            last_ord = date.fromisoformat(last_active).toordinal()
            is_continuation = last_ord == yesterday
        except ValueError:
            is_continuation = False

    current = (current + 1) if is_continuation else 1
    best = max(best, current)

    await db.execute(
        "UPDATE streaks SET current = ?, best = ?, last_active = ? WHERE user_id = ?",
        (current, best, today, user_id),
    )
    await db.commit()
