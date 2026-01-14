from aiogram import types, Router, F, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.types import ChatMemberAdministrator, ChatMemberOwner
from aiogram.exceptions import TelegramForbiddenError
from aiogram.types import ReplyKeyboardRemove
from states.request_codes import IlovaState, OyinState, KinoState
from aiogram.types import InputMedia
from aiogram.types import ContentType

from loader import bot
from filters.is_admin import check_admin
from keyboards.default.btns import admin_kb
from utils.db_api.functions_database import add_app_to_db, add_film_to_db, add_game_to_db, game_exists,get_game_code_by_file, get_app_code_by_file, app_exists, kino_exists,get_kino_code_by_file,get_last_kino_code, get_last_app_code, get_last_game_code
from keyboards.inline.inline_kb import visit_bot

router = Router()


@router.message(Command('admin'))
async def admin_panel(message: types.Message):
    if not check_admin(message.from_user.id):
        return
    
    await message.answer(
        text="<b>Admin panel</b>",
        reply_markup= admin_kb
    )


@router.message(F.text == "Ilova qoshish")
async def start_add_channel(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if not check_admin(user_id=user_id):
        await message.answer(
            text="Bu funksiya faqat admin uchun",
        )
        return
    await state.set_state(IlovaState.file_id)
    await message.answer("Qo'shmoqchi bo'lgan ilovangizni yuboring:")

@router.message(IlovaState.file_id)
async def install_file_id(message: types.Message, state: FSMContext):
    if not message.document:
        await message.answer("❌ Iltimos faqat fayl yuboring")
        return

    file_id = message.document.file_id

    kod = get_app_code_by_file(file_id)
    if app_exists(file_id):
        await message.answer(f"⚠️ Bu ilova avval qo‘shilgan\n🎟 Kodi: {kod}")
        await state.clear()
        return

    await state.update_data(file_id=file_id)
    last_code = get_last_app_code()
    await message.answer(f"📝 Endi ilova uchun caption (tavsif) yozing\nOxirgi qo'shilgan ilova 🎟 kodi: {last_code}")
    await state.set_state(IlovaState.caption)
ILOVA_ID = -1003555006797
@router.message(IlovaState.caption)
async def get_app_caption(message: Message, state: FSMContext):
    await state.update_data(caption=message.text)
    data = await state.get_data() 

    file_id = data["file_id"] #Data (dictionary) "file_id" : "AS7WTQSAAJ" 
    caption = data["caption"]
    # DATABASEGA SAQLASH
    add_app_to_db(file_id, caption)

    await message.answer("🖼 Kanalga yuborish uchun <b>Ilova</b> rasmini tashlang:")
    await state.set_state(IlovaState.img)
@router.message(IlovaState.img, F.photo)
async def send_game_to_channel(message: types.Message, state: FSMContext, bot: Bot):
    photo_id = message.photo[-1].file_id
    data = await state.get_data()

    await bot.send_photo(
        chat_id=ILOVA_ID,
        photo=photo_id,
        caption=data["caption"],
        reply_markup=visit_bot
    )

    await message.answer("Ilova muvaffaqiyatli qo‘shildi va kanalga yuborildi✅")
    await state.clear()

@router.message(F.text == "Oyin qoshish")
async def get_add_file_id(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if not check_admin(user_id=user_id):
        await message.answer(
            text="Bu funksiya faqat admin uchun❌",
        )
        return
    await state.set_state(OyinState.file_id)
    await message.answer("Qo'shmoqchi bo'lgan o'yiningizni yuboring:")

@router.message(OyinState.file_id)
async def install_file_id(message: types.Message, state: FSMContext):
    if not message.document:
        await message.answer("❌ Iltimos faqat fayl yuboring")
        return

    file_id = message.document.file_id
 
    kod = get_game_code_by_file(file_id)
    if game_exists(file_id):
        await message.answer(f"⚠️ Bu o‘yin avval qo‘shilgan\n🎟 Kodi: {kod}")
        await state.clear()
        return

    last_code = get_last_game_code()
    await state.update_data(file_id=file_id)
    await message.answer(f"📝 Endi o'yin uchun caption (tavsif) yozing\nOxirgi qo'shilgan o'yin 🎟 kodi: {last_code}")
    await state.set_state(OyinState.caption)
OYIN_ID = -1003661667802
@router.message(OyinState.caption)
async def get_app_caption(message: Message, state: FSMContext):
    caption = message.text
    await state.update_data(caption=caption)

    data = await state.get_data()

    file_id = data["file_id"] #Data (dictionary) "file_id" : "AS7WTQSAAJ" 
    caption = data["caption"]

    # DATABASEGA SAQLASH
    add_game_to_db(file_id, caption)
    await message.answer("🖼 Kanalga yuborish uchun <b>Oyin</b> rasmini tashlang:")
    await state.set_state(OyinState.img)
@router.message(OyinState.img, F.photo)
async def send_game_to_channel(message: types.Message, state: FSMContext, bot: Bot):
    photo_id = message.photo[-1].file_id
    data = await state.get_data()

    await bot.send_photo(
        chat_id=OYIN_ID,
        photo=photo_id,
        caption=data["caption"],
        reply_markup=visit_bot
    )


    await message.answer("O'yin muvaffaqiyatli qo‘shildi va kanalga yuborildi✅")
    await state.clear()

@router.message(F.text == "Kino qoshish")
async def get_add_file_id(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if not check_admin(user_id=user_id):
        await message.answer(
            text="Bu funksiya faqat admin uchun❌",
        )
        return
    await state.set_state(KinoState.video_id)
    await message.answer("Qo'shmoqchi bo'lgan kinoingizni yuboring:")

@router.message(KinoState.video_id)
async def install_video_id(message: types.Message, state: FSMContext):
    if not message.video:
        await message.answer("❌ Faqat VIDEO yuborish mumkin!")
        return

    file_id = message.video.file_id

    kod = get_kino_code_by_file(file_id)
    if kino_exists(file_id):
        await message.answer(f"⚠️ Bu kino avval qo‘shilgan\n🎟 Kodi: {kod}")
        await state.clear()
        return

    last_code = get_last_kino_code()
    await state.update_data(file_id=file_id)
    await message.answer(f"📝 Endi Kino uchun caption (tavsif) yozing\nOxirgi qo'shilgan kino 🎟 kodi: {last_code}")
    await state.set_state(KinoState.caption)
CHANNEL_ID = -1003194196676 # kinolar kanaling ID si
@router.message(KinoState.caption)
async def get_app_caption(message: Message, state: FSMContext):
    caption = message.text
    await state.update_data(caption=caption)
    data = await state.get_data()

    caption = data["caption"]
    file_id = data["file_id"] #Data (dictionary) "file_id" : "AS7WTQSAAJ" 

    # DATABASEGA SAQLASH
    add_film_to_db(file_id, caption)
    # kino_id = caption.split()[-1]  # 3 ni oladi
    await message.answer("🖼 Kanalga yuborish uchun <b>Kino</b> rasmini tashlang:")
    await state.set_state(KinoState.img)


@router.message(KinoState.img, F.photo)
async def get_image_and_send(message: types.Message, state: FSMContext, bot: Bot):
    photo_id = message.photo[-1].file_id

    data = await state.get_data()
    caption = data["caption"]

    await bot.send_photo(
        chat_id=CHANNEL_ID,
        photo=photo_id,
        caption=caption,
        reply_markup=visit_bot
    )

    await message.answer(
        f"Kino qo‘shildi va kanalga yuborildi✅")
    await state.clear()

@router.message(F.text=="🔙Chiqish")
async def exit_menu(message: types.Message):
    await message.answer(
        "Menyudan chiqdingiz ✅",
        reply_markup=ReplyKeyboardRemove()
    )


