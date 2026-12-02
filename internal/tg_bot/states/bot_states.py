from aiogram.fsm.state import State, StatesGroup


class SolveStates(StatesGroup):
    waiting_for_answer = State()
