from aiogram import Router, F
from aiogram.types import Message

from bot import context
from bot.services.progress import get_user_by_tg_id
from bot.ui import texts, keyboards


router = Router()


@router.message(F.text == "Профиль")
async def show_profile(message: Message) -> None:
    if context.db is None:
        await message.answer("Сервис временно недоступен.")
        return

    async with await context.db.connect() as db:
        user = await get_user_by_tg_id(db, message.from_user.id)
        if not user:
            await message.answer("Напиши /start, чтобы начать.")
            return

        async with db.execute(
            "SELECT COUNT(*) AS cnt FROM progress WHERE user_id = ? AND status = 'completed'",
            (user["id"],),
        ) as cursor:
            row = await cursor.fetchone()
            completed = row["cnt"] if row else 0

        async with db.execute(
            "SELECT current, best FROM streaks WHERE user_id = ?",
            (user["id"],),
        ) as cursor:
            row = await cursor.fetchone()
            current = row["current"] if row else 0
            best = row["best"] if row else 0

    text = (
        f"{texts.PROFILE}\n"
        f"Уровень: {user['level']}\n"
        f"Пройдено уроков: {completed}\n"
        f"Серия дней: {current} (лучшее: {best})"
    )
    await message.answer(text, reply_markup=keyboards.main_menu_kb())
