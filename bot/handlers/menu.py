from aiogram import Router, F
from aiogram.types import Message

from bot.ui import keyboards


router = Router()


@router.message(F.text == "Настройки")
async def settings_stub(message: Message) -> None:
    await message.answer("Настройки появятся в следующих версиях.", reply_markup=keyboards.main_menu_kb())


@router.message()
async def fallback(message: Message) -> None:
    await message.answer("Выбери действие в меню.", reply_markup=keyboards.main_menu_kb())
