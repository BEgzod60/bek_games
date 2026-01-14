from aiogram import types, Router
from aiogram.filters import Command

router = Router()

@router.message(Command('xizmat'))
async def help(message:types.Message):
    await message.answer(
    text = """<b>--- Bizda bir necha xizmatlar bor❗️---</b>

📌Bot yaratish xizmati arzon va ishonchli tarzda 💯

📌Pubg mobile oyini uchun <i>Uc servic xizmati 🇺 🇨</i>

📌AI sun'iy intellekt xizmatlari bo'yicha mana shu ❕👉@begzodmavlonov admin bilan bog'laning❕
""")
