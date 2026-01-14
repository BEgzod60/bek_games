from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
# from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup, ReplyKeyboardMarkup

kb = ReplyKeyboardMarkup(
    keyboard=[
      [KeyboardButton(text="Ilovalar📱"), KeyboardButton(text="O'yinlar🕹")],
      [KeyboardButton(text="Kinolar🎥"), KeyboardButton(text="Musiqalar🎵")],
      [KeyboardButton(text="Instagram hashtags")] 
    ],
    resize_keyboard=True
)

hashtags = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⚜️Lamborghini Aventador⚜️"),KeyboardButton(text="⚡New AI Tools")],
        [KeyboardButton(text="🏁 Exotic Ride Everyday"),KeyboardButton(text="⚜️ Mercedes-Benz ⚜️")],
        [KeyboardButton(text="No Problem"),KeyboardButton(text="2M thank you🍋")],
        [KeyboardButton(text='⚜️𝐁𝐌𝐖⚜️'),KeyboardButton(text="Mbappe🐢")],
        [KeyboardButton(text="Chiqish")]
    ]
)

admin_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ilova qoshish"), KeyboardButton(text="Oyin qoshish")],
        [KeyboardButton(text="Kino qoshish")],
        [KeyboardButton(text="🔙Chiqish")]
    ],
    resize_keyboard=True
)


# inline_kb = InlineKeyboardMarkup(
#     inline_keyboard= [
#         [InlineKeyboardButton(text= "💵 Dollar ➜ 🇺🇿 So‘m", callback_data="kurs_uz"), InlineKeyboardButton(text = "🇺🇿 So‘m ➜ 💵 Dollar",callback_data="kurs_ru")]
# ]
# )

exit = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔙Ortga qaytish")]
    ],resize_keyboard=True
)