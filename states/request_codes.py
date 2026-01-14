from aiogram.fsm.state import State, StatesGroup

class IlovaState(StatesGroup):
    file_id = State()
    caption = State()
    img = State()

class OyinState(StatesGroup):
    file_id = State()
    caption = State()
    img = State()

class KinoState(StatesGroup):
    video_id = State()
    caption = State()
    img = State()
