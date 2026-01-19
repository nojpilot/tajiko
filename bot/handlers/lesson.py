from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot import context
from bot.state import UserStates
from bot.services import content_loader
from bot.services.lesson_engine import format_lesson_intro, format_examples, format_dialogue
from bot.services.progress import get_user_by_tg_id, get_next_lesson_id, mark_lesson_complete, touch_activity
from bot.services.srs import upsert_item
from bot.ui import texts, keyboards


router = Router()


@router.message(F.text == "Начать урок")
async def start_lesson(message: Message, state: FSMContext) -> None:
    if context.db is None:
        await message.answer("Сервис временно недоступен.")
        return

    async with await context.db.connect() as db:
        user = await get_user_by_tg_id(db, message.from_user.id)
        if not user:
            await message.answer("Напиши /start, чтобы начать.")
            return

        lesson_id = await get_next_lesson_id(db, user["id"], user["level"])
        if not lesson_id:
            await message.answer(texts.NO_LESSONS, reply_markup=keyboards.main_menu_kb())
            return

    lesson = content_loader.get_lesson(lesson_id)
    if not lesson:
        await message.answer(texts.NO_LESSONS, reply_markup=keyboards.main_menu_kb())
        return

    await state.set_state(UserStates.lesson_in_progress)
    await state.update_data(lesson_id=lesson.id)

    await message.answer(format_lesson_intro(lesson))
    await message.answer(format_examples(lesson))
    await message.answer(format_dialogue(lesson))
    await message.answer("Когда будешь готов, заверши урок.", reply_markup=keyboards.lesson_done_kb())


@router.message(UserStates.lesson_in_progress, F.text == "Завершить урок")
async def finish_lesson(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    lesson_id = data.get("lesson_id")
    if not lesson_id:
        await message.answer("Не найден активный урок.")
        await state.set_state(UserStates.main_menu)
        await message.answer(texts.MENU, reply_markup=keyboards.main_menu_kb())
        return

    if context.db is None:
        await message.answer("Сервис временно недоступен.")
        return

    lesson = content_loader.get_lesson(lesson_id)

    async with await context.db.connect() as db:
        user = await get_user_by_tg_id(db, message.from_user.id)
        if user:
            await mark_lesson_complete(db, user["id"], lesson_id, score=1.0)
            await touch_activity(db, user["id"])
            if lesson:
                for item in lesson.srs.get("items", []):
                    item_id = item.get("id")
                    if item_id:
                        await upsert_item(db, user["id"], item_id, quality=4)

    await state.set_state(UserStates.main_menu)
    await message.answer(texts.LESSON_DONE, reply_markup=keyboards.main_menu_kb())
