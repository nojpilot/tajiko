from __future__ import annotations

from datetime import datetime, timedelta


def sm2(quality: int, ef: float, interval: int, reps: int) -> tuple[float, int, int]:
    quality = max(0, min(5, quality))
    if quality < 3:
        reps = 0
        interval = 1
    else:
        if reps == 0:
            interval = 1
        elif reps == 1:
            interval = 6
        else:
            interval = int(round(interval * ef))
        reps += 1
    ef = ef + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    ef = max(1.3, ef)
    return ef, interval, reps


def next_due_at(interval_days: int) -> str:
    return (datetime.utcnow() + timedelta(days=interval_days)).isoformat()


async def upsert_item(db, user_id: int, item_id: str, quality: int) -> None:
    async with db.execute(
        "SELECT ef, interval, reps FROM srs_items WHERE user_id = ? AND item_id = ?",
        (user_id, item_id),
    ) as cursor:
        row = await cursor.fetchone()

    if row:
        ef, interval, reps = row["ef"], row["interval"], row["reps"]
        new_ef, new_interval, new_reps = sm2(quality, ef, interval, reps)
    else:
        new_ef, new_interval, new_reps = sm2(quality, 2.5, 1, 0)

    due_at = next_due_at(new_interval)

    await db.execute(
        """
        INSERT INTO srs_items (user_id, item_id, ef, interval, reps, due_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(user_id, item_id) DO UPDATE SET
            ef=excluded.ef,
            interval=excluded.interval,
            reps=excluded.reps,
            due_at=excluded.due_at
        """,
        (user_id, item_id, new_ef, new_interval, new_reps, due_at),
    )
    await db.commit()


async def get_due_items(db, user_id: int, limit: int = 10) -> list[dict]:
    async with db.execute(
        """
        SELECT item_id, due_at FROM srs_items
        WHERE user_id = ? AND datetime(due_at) <= datetime('now')
        ORDER BY datetime(due_at) ASC
        LIMIT ?
        """,
        (user_id, limit),
    ) as cursor:
        rows = await cursor.fetchall()
    return [{\"item_id\": row[\"item_id\"], \"due_at\": row[\"due_at\"]} for row in rows]
