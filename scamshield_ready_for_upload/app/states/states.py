from aiogram.fsm.state import State, StatesGroup

class AgronomStates(StatesGroup):
    waiting_for_disease_image = State()
    waiting_for_location = State()
    chatting_with_ai = State()
