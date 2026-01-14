from loader import dp,bot
from aiogram import  types
from aiogram.filters import CommandStart, Command
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands
import asyncio
from aiogram.fsm.context import FSMContext
from handlers.users.start import router
from handlers.users.help import router as help_router
from handlers.users.info import router as info_router
from handlers.users.xizmat import router as xizmat_router
from handlers.users.admin import router as admin_router
from utils.db_api.codes import new_codes_tables



    
async def main():
    await set_default_commands(bot)
    await on_startup_notify(bot)
    # dp.message.middleware(CheckSubscribeMiddleware(bot=bot))
    # dp.callback_query.middleware(CheckSubscribeMiddleware(bot))
    
    new_codes_tables()
    dp.include_router(router)
    dp.include_router(help_router)
    dp.include_router(info_router)
    dp.include_router(xizmat_router)
    dp.include_router(admin_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())