from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from bot import context
from bot.state import UserStates
from bot.services.progress import get_or_create_user, touch_activity
from bot.ui import texts, keyboards


router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    if context.db is None or context.settings is None:
        await message.answer("Сервис временно недоступен.")
        return

    async with await context.db.connect() as db:
        user = await get_or_create_user(
            db,
            tg_id=message.from_user.id,
            username=message.from_user.username,
            timezone=context.settings.tz,
        )
        await touch_activity(db, user["id"])

    await state.set_state(UserStates.main_menu)
    await message.answer(texts.WELCOME, reply_markup=keyboards.main_menu_kb())
