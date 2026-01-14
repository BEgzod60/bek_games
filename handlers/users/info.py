from aiogram import types, Router
from aiogram.filters import Command

router = Router()

@router.message(Command('info'))
async def help(message:types.Message):
    await message.answer(
    text = """Bot haqida qisqacha ma'lumot❗️

<b>Bot 06.01.2026 sanasida Begzod Mavlonov tomondan yaratildi✅</b>
----------------------------------------------------------------------------------------
⭕️Bu botda siz xilma xil turlardagi va ayni damda urf bolayotgan <b>o'yinlarni mod versiyalarini</b>, <b>ilovalar, filmar va trentdagi musiqalarni</b> topishingiz mumkin ✅ 
Va hattoki "PC" komputer versiyasidagi o'yinlarni mobil formatini topasiz 💯""")
    