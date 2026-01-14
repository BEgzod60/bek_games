from aiogram.fsm.state import State, StatesGroup

class Registration(StatesGroup):
    name = State()
    texno = State()
    number = State()
    country = State()
    money = State()
    job = State()
    time = State()
    maqsad = State()
    confirm = State()

class IshJoy(StatesGroup):
    name = State()
    texno = State()
    number = State()
    country = State()
    money = State()
    job = State()
    time = State()
    maqsad = State()
    confirm = State()

class Xodim(StatesGroup):
    idora = State()
    texno = State()
    number = State()
    country = State()
    masul = State()
    time = State()
    ish_time = State()
    maosh = State()
    malumot = State()
    confirm = State()

class Ustoz(StatesGroup):
    name = State()
    texno = State()
    number = State()
    country = State()
    money = State()
    job = State()
    time = State()
    maqsad = State()
    confirm = State()

class Sherik(StatesGroup):
    name = State()
    texno = State()
    number = State()
    country = State()
    money = State()
    job = State()
    time = State()
    maqsad = State()
    confirm = State()

class KURS(StatesGroup):
    dollar = State()
    som = State()
    tenge = State()
    