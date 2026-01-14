from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def subscribe_keyboard():
    buttons = [
        [InlineKeyboardButton(text="📢 1-kanal", url="https://t.me/bek_films_uz")],
        [InlineKeyboardButton(text="📢 2-kanal", url="https://t.me/bek_oyinlar")],
        [InlineKeyboardButton(text="📢 3-kanal", url="https://t.me/bek_ilovalar")],
        [InlineKeyboardButton(text="✅ Tekshirish", callback_data="check_sub")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)



def app_kanal():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Ilova Kanali📱", url="https://t.me/bek_ilovalar")]
        ]
    )
    return kb


def game_kanal():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="O'yin Kanali🕹", url="https://t.me/bek_oyinlar")]
        ]
    )
    return kb

def film_kanal():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Film Kanali🎥", url="https://t.me/bek_films_uz")]
        ]
    )
    return kb

def music_kanal():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Musiqa Kanali🎼", url="https://t.me/bekgames_music")]
        ]
    )
    return kb

visit_bot = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎮 Botga o'tish",
                    url="https://t.me/bek_gamesuz_bot"  # sening bot link
                )
            ]
        ]
    )