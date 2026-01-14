from aiogram import types, Router, F, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, callback_query
from functions.check_subs import check_subscriptions
from keyboards.inline.inline_kb import subscribe_keyboard
from keyboards.default.btns import kb, exit,hashtags
from keyboards.inline.inline_kb import film_kanal, game_kanal, app_kanal, music_kanal
from utils.db_api.functions_database import check_app_code, check_film_code, check_game_code
from states.waiting_code import AppCode, GameCode, FilmCode, Music, Hashtags


router = Router()

@router.message(Command("start"))
async def start_handler(message: types.Message):
    is_subscribed = await check_subscriptions(message.bot, message.from_user.id)

    if not is_subscribed:
        await message.answer(
            "❗ Botdan foydalanish uchun quyidagi kanallarga obuna bo‘ling:",
            reply_markup=subscribe_keyboard()
        )
        return

    await message.answer(
        f"Salom <i>{message.from_user.full_name}</i> 👋\n<b>Bizning botimizga tashrif buyurganingizdan\nBag'oyatda hursandmiz☺️\n\nBizning Instagram tarmoqlarimiz https://www.instagram.com/bakht1yorvich?igsh=OXF2MThyMXVreHBr\n\nBarcha yangi videolar shu profilda chiqadi😉\nObuna bo'lishingizni so'rab qolaman🥹\nKanal rivoji uchun❗️</b>", reply_markup=kb
    )


@router.callback_query(F.data == "check_sub")
async def check_sub_callback(callback: types.CallbackQuery):
    is_subscribed = await check_subscriptions(
        callback.bot,
        callback.from_user.id
    )


    await callback.answer()

    if not is_subscribed:
        await callback.message.answer(
            "❌ Hali barcha kanallarga obuna bo‘lmading!"
        )
        return
    await callback.message.delete()
    await callback.message.answer(
        "✅ Rahmat! Endi botdan foydalanishingiz mumkin."
    )

@router.message(F.text == "Ilovalar📱")
async def send_app(message: types.Message, bot:Bot, state:FSMContext):
    await message.answer(
        text = "<b><i>O'zingizga kerakli bo'lgan ilova kodini kiriting:</i></b>\n<b>Ilovalarning kodlarini pastdagi 👇 kanaldan topasiz❗️</b>",reply_markup=app_kanal(),
    )
    await message.answer("<b>ESLATMA:</b> Ortga qaytish tugmasini bossangiz <b>bosh menu</b> ga qaytasiz🔙",reply_markup=exit)
    await state.set_state(AppCode.waiting_for_app_code)
@router.message(AppCode.waiting_for_app_code)
async def handle_app_code(message: types.Message, bot: Bot, state: FSMContext):
    if message.text == "🔙Ortga qaytish":
        await state.clear()
        await message.answer("Asosiy menyuga qaytdingiz ✅", reply_markup=kb)
        return 
    
    user_code = message.text
    all = check_app_code(user_code)

    channel_kb = app_kanal()

    if all:
        document_id, caption = all
        await bot.send_document(
            chat_id=message.chat.id,
            document=document_id,
            caption=caption,
            reply_markup=channel_kb
        )
    else:
        await message.answer(
            "<b><i>Afsuski bunday Kod dagi ilova topilmadi⚠️</i>\n\nKodni yaxshilab tekshirib ko'ring yoki pastdagi kanalga o'tib boshqa kod kiriting‼️</b>",
            reply_markup=channel_kb
        )


@router.message(F.text == "O'yinlar🕹")
async def send_app(message: types.Message, state: FSMContext):
    await message.answer(
        text = "<b><i>O'zingizga kerakli bo'lgan o'yin kodini kiriting:</i></b>\n\n<b>O'yinlarning kodlarini pastdagi 👇 kanaldan topasiz</b>❗️",reply_markup=game_kanal()
    )
    await message.answer("<b>ESLATMA:</b> Ortga qaytish tugmasini bossangiz <b>bosh menu</b> ga qaytasiz🔙",reply_markup=exit)
    await state.set_state(GameCode.waiting_for_game_code)
@router.message(GameCode.waiting_for_game_code)
async def handle_game_code(message: types.Message, bot: Bot, state: FSMContext):
    if message.text == "🔙Ortga qaytish":
        await state.clear()
        await message.answer("Asosiy menyuga qaytdingiz ✅", reply_markup=kb)
        return 
    
    user_code = message.text
    all = check_game_code(user_code)

    channel_kb = game_kanal()

    if all:
        document_id, caption = all
        await bot.send_document(
            chat_id=message.chat.id,
            document=document_id,
            caption=caption,
            reply_markup=channel_kb
        )

    else:
        await message.answer(
            "<b><i>Afsuski bunday Kod dagi o'yin topilmadi⚠️</i>\n\nKodni yaxshilab tekshirib ko'ring yoki pastdagi kanalga o'tib boshqa kod kiriting‼️</b>",
            reply_markup=channel_kb
        )


@router.message(F.text == "Kinolar🎥")
async def send_app(message: types.Message, state:FSMContext):
    await message.answer(
        text = "<b><i>O'zingizga kerakli bo'lgan kino kodini kiriting:</i></b>\n\n<b>Kinolarning kodlarini pastdagi 👇 kanaldan topasiz❗️</b>",reply_markup=film_kanal()
    )
    await message.answer("<b>ESLATMA:</b> Ortga qaytish tugmasini bossangiz <b>bosh menu</b> ga qaytasiz🔙",reply_markup=exit)
    await state.set_state(FilmCode.waiting_for_film_code)
@router.message(FilmCode.waiting_for_film_code)
async def handle_game_code(message: types.Message, bot: Bot, state: FSMContext):
    if message.text == "🔙Ortga qaytish":
        await state.clear()
        await message.answer("Asosiy menyuga qaytdingiz ✅", reply_markup=kb)
        return 
    user_code = message.text
    all = check_film_code(user_code)

    channel_kb = film_kanal()

    if all:
        film_id, caption = all
        await bot.send_video(
            chat_id=message.chat.id,
            video=film_id,
            caption=caption,
            reply_markup=channel_kb
        )
    else:
        await message.answer(
            "<b><i>Afsuski bunday Kino topilmadi⚠️</i>\n\nKodni yaxshilab tekshirib ko'ring yoki pastdagi kanalga o'tib boshqa kod kiriting‼️</b>",
            reply_markup=channel_kb
        )


@router.message(F.text == "Musiqalar🎵")
async def send_music(message: types.Message):
    await message.answer(
        text = "<b><i>Ayni damda hit bo'layotgan barcha qo'shiqlar pastdagi 👇 kanalimizda joylashgan❗️</i></b>",reply_markup=music_kanal()
    )
    await message.answer("<b>ESLATMA:</b> Ortga qaytish tugmasini bossangiz <b>bosh menu</b> ga qaytasiz🔙",reply_markup=exit)
    if message.text == "🔙Ortga qaytish":
        await message.answer("Asosiy menyuga qaytdingiz ✅", reply_markup=kb)

@router.message(F.text == "Instagram hashtags")
async def hashtag(message: types.Message):
    await message.answer("Quyidagilardan birini tanlang:",reply_markup=hashtags)
@router.message(F.text == "⚜️Lamborghini Aventador⚜️")
async def lamborghini(message: types.Message):
    await message.answer("""⚜️ Lamborghini Aventador ⚜️
.
.
LUXURY LIFE IN STYLE 🚀 #lamborghini #lamborghiniaventador #luxurycars #supercars #carsofinstagram #luxurylifestyle #lamborghinivideo #exoticcars #carporn #supercarsofinstagram #luxurycarclub #carstagram #luxuryauto #lamborghiniclub #automotive #luxury #lamborghinilover #rich_lifestyle #supercar #dreamcars #carphotography #luxurylife #exoticcarsofinstagram #sportscar #luxuryvehicles #lamborghinigang #carsoftheday #luxurymotors #luxurylife_style #fastcars #exotic_supercars #lamborghiniworld #lamborghinigallery""")

@router.message(F.text == "⚡New AI Tools")
async def ai_tools(message: types.Message):
    await message.answer("""⚡ New AI Tools / Future of Tech
.
.
AI is changing the world! 🤖 #ArtificialIntelligence #AI #TechTrends #FutureTech #MachineLearning #DeepLearning #Innovation #TechLife #DigitalTransformation #Automation #AIRevolution #DataScience #CodingLife #TechCommunity #TechDaily #ReelsTech #InstaTech #GadgetLover #InnovationNation #AIWorld #SmartTech #TechInspo""")

@router.message(F.text == "🏁 Exotic Ride Everyday")
async def boq_tools(message: types.Message):
    await message.answer("""🏁 Exotic Ride Everyday
.
.
Dream big, ride fast! 💨 #supercars #luxurycars #carsofinstagram #exoticcars #speedlife #carenthusiast #sportscars #supercarsofinstagram #auto #carporn #carlover #motivation #dreamcars #performancecars #cargram #luxurylife #enginepower #carspotting #caraddict""")
    
@router.message(F.text == "⚜️ Mercedes-Benz ⚜️")
async def bosq_tools(message: types.Message):
    await message.answer("""⚜️ Mercedes-Benz ⚜️
.
.
MERSEDES GCLASS AMG #mercedesbenz #rich_goldie7 #mersedes #mersedes_benz #mersedess63amg #mersedesamg #mersedesbenzamg #mersedeseclass #mersedes_benz #mersedesesgclass #mersedesesgclass63 #mersedess500 #rich_goldie7 #mersedessclass #mersedesbenz #mersedesbrabus #luxurylife #luxurylifestyle #luxurycars #luxurycar #luxuryamg #rich_goldie7 #mersedesbaymach #brabus800 #brabus900 #brabus850 #brabus700 #brabusg63 #brabusg800 #brabusg700 #g63brabus #brabusg800 #rich_goldie7 #brabusgclass #luxuerycars
""")

@router.message(F.text == "No Problem")
async def bosq_toolss(message: types.Message):    
    await message.answer("""No problem! Here’s the information about the Mercedes CLR GTR:

The Mercedes CLR GTR is a remarkable racing car celebrated for its outstanding performance and sleek design. Powered by a potent 6.0-liter V12 engine, it delivers over 600 horsepower. 🔧

Acceleration from 0 to 100 km/h takes approximately 3.7 seconds, with a remarkable top speed surpassing 320 km/h. 🥇

Incorporating advanced aerodynamic features and cutting-edge stability technologies, the CLR GTR ensures exceptional stability and control, particularly during high-speed maneuvers. 💨

Originally priced around $1.5 million, the Mercedes CLR GTR is considered one of the most exclusive and prestigious racing cars ever produced. 💰

Its limited production run of just five units adds to its rarity, making it highly sought after by racing enthusiasts and collectors worldwide. 🌎

Join my Instagram, there are regular quizzes about cars and automotive news📱

I invite you to my Telegram channel where you c#uzbekstar #khiva #telegram_yulduzlari #uzbekstars🇺🇿 #filmuz #megayulduz #tezkor #uzbekistan_inst #tashkent🇺🇿 #tashkentcity #uz_sevgim #urgench #bukhara #instatashkent #andijon #navoi #toshkent #tashkent #tashkentcit #tashkentcity #tashken #uznex #video #интересное #топ #ufc229 #звезда #tiktok #uzbekstar #khiva #instagramaviationlovers duzlari #uzbekstars🇺🇿#filmuz #megayulduz #tezkor #uzbekistan_inst #tashkent🇺🇿 #tashkentcity #uz_sevgim #urgench #bukhara #instatashkent #andijon #navoi #toshkent #tashkent #tashkentcit #tashkentcity #tashken #uznex #video #интересное #топ #ufc229 #звезда #tiktok #instagramaviation

""")

@router.message(F.text == "2M thank you🍋")
async def bosq_tsoolss(message: types.Message):    
    await message.answer("""2M thank you🍋

#bnwphotography #shermuhammedoff  #photograph #newbornphotography #photogram #portraitphotography #iphonephotography #blackandwhitephotography #photos #photographyislifee #weddingphotographer #dronephotography #landscapephotography #foodphotography #architecturephotography #photographylover #shermuhammedoff  #streetphotographer #fashionphotography #urbanphotography #photographysouls #photomodel #travelphoto #photographyislife #photographie #fashionphotographer #photographers #lifestylephotography #toyphotography #canon_photos #shermuhammedoff  #familyphotography #filmphotography
#qandiyor_bro #tushuncha_ol #denov_ako
""")

@router.message(F.text == "⚜️𝐁𝐌𝐖⚜️")
async def bosq_toolsss(message: types.Message):
    await message.answer("""⚜️𝐁𝐌𝐖⚜️
.
.
.
.
.
⚜️𝐁𝐌𝐖 𝐌5𝐅90𝐂𝐎𝐌𝐏𝐄𝐓𝐈𝐓𝐈𝐎𝐍⚜️
#bmwm3 #bmwm4 #bmwm5
#bmwm6 #bmwm8 #bmwseries
#bmwf90 #rich_goldie7 #bmwi5 #bmwxm
#bmwx7 #bmwx8 #bmwe60
#bmwlovers #bmwfan #bmwlife
#bmwamg #m4 #gt #bmwi7 #bmwe34
#bmw46 #rich_goldie7 #bmww12 #bmwm9
#competition #bmwm850i #bwm
#bmw #gpower #leve #perfomense
""")
@router.message(F.text == "Mbappe🐢")
async def bosq_toolsss(message: types.Message):
    await message.answer("""Mbappe 🐢 Best Striker in the world🌎
.
.
#mbappe #messi #neymar #psg #football #fifa #ronaldo #realmadrid #championsleague #soccer #cr #france #cristianoronaldo #ligue #futbol #kylianmbappe #paris #premierleague #parissaintgermain #laliga #neymarjr #barcelona #worldcup #leomessi #ucl #icicestparis #cristiano #benzema #euro #juventus""")    

@router.message(F.text == "Chiqish")
async def bosq_toolsssg(message: types.Message):
    await message.answer("Asosiy menu✅",reply_markup=kb)

