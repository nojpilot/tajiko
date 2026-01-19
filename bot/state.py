from aiogram.fsm.state import State, StatesGroup


class UserStates(StatesGroup):
    onboarding = State()
    main_menu = State()
    lesson_in_progress = State()
    review_in_progress = State()
    checkpoint_in_progress = State()
