from bot.handlers.start import router as start_router
from bot.handlers.lesson import router as lesson_router
from bot.handlers.review import router as review_router
from bot.handlers.profile import router as profile_router
from bot.handlers.menu import router as menu_router

routers = [
    start_router,
    lesson_router,
    review_router,
    profile_router,
    menu_router,
]
