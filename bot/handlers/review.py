from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot import context
from bot.state import UserStates
from bot.services.content_loader import get_srs_item
from bot.services.progress import get_user_by_tg_id, touch_activity
from bot.services.srs import get_due_items, upsert_item
from bot.ui import texts, keyboards


router = Router()


@router.message(F.text == "Повторение")
async def start_review(message: Message, state: FSMContext) -> None:
    if context.db is None:
        await message.answer("Сервис временно недоступен.")
        return

    async with await context.db.connect() as db:
        user = await get_user_by_tg_id(db, message.from_user.id)
        if not user:
            await message.answer("Напиши /start, чтобы начать.")
            return

        due_items = await get_due_items(db, user["id"], limit=5)

    if not due_items:
        await message.answer(texts.REVIEW_EMPTY, reply_markup=keyboards.main_menu_kb())
        return

    await state.set_state(UserStates.review_in_progress)
    await state.update_data(queue=due_items)

    first = due_items[0]["item_id"]
    item = get_srs_item(first)
    if not item:
        await message.answer("Карточка не найдена.")
        return

    await message.answer(
        f"Повторим: {item.get('ru', '')}\nНапиши по-таджикски:"
    )


@router.message(UserStates.review_in_progress)
async def handle_review_answer(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    queue = data.get("queue", [])
    if not queue:
        await state.set_state(UserStates.main_menu)
        await message.answer(texts.MENU, reply_markup=keyboards.main_menu_kb())
        return

    current = queue.pop(0)
    item = get_srs_item(current["item_id"]) or {}
    expected = (item.get("tg") or "").strip()
    answer = message.text.strip()

    quality = 5 if answer == expected else 2

    if context.db is None:
        await message.answer("Сервис временно недоступен.")
        return

    async with await context.db.connect() as db:
        user = await get_user_by_tg_id(db, message.from_user.id)
        if user:
            await upsert_item(db, user["id"], current["item_id"], quality=quality)
            await touch_activity(db, user["id"])

    if answer == expected:
        await message.answer("Верно!")
    else:
        await message.answer(f"Правильно: {expected}")

    if not queue:
        await state.set_state(UserStates.main_menu)
        await message.answer("Повторение завершено.", reply_markup=keyboards.main_menu_kb())
        return

    await state.update_data(queue=queue)
    next_item = get_srs_item(queue[0]["item_id"]) or {}
    await message.answer(f"Следующее: {next_item.get('ru', '')}")
