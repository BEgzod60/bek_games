from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest

CHANNELS = [
    "@bek_films_uz",
    "@bek_oyinlar",
    "@bek_ilovalar"
]

async def check_subscriptions(bot: Bot, user_id: int) -> bool:
    for channel in CHANNELS:
        try:
            member = await bot.get_chat_member(channel, user_id)
            if member.status in ("left", "kicked"):
                return False
        except TelegramBadRequest as e:
            print(f"Xato kanal tekshiruvda: {channel} -> {e}")
            return False
    return True
