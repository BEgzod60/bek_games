from aiogram import types, Router
from aiogram.filters import Command

router = Router()

@router.message(Command('help'))
async def help(message:types.Message):
    await message.answer(
    text = """/start - <b>botni qayta ishga tushirish 🔄</b>
/help - <b>🆘 Yordam</b>
/info - <b>❕ Bot haqida ma'lumot</b>
/xizmat - <b>🤝 Xizmatlar</b> 
""")
