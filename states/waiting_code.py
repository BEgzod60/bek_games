from aiogram.fsm.state import State, StatesGroup

class AppCode(StatesGroup):
    waiting_for_app_code = State()

class GameCode(StatesGroup):
    waiting_for_game_code = State()

class FilmCode(StatesGroup):
    waiting_for_film_code = State()

class Music(StatesGroup):
    waiting_for_music_code = State()

class Hashtags(StatesGroup):
    waiting_for_hashtag = State()