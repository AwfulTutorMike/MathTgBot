from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from internal.application.application import Application
from internal.domain.model.value_object import Difficulty
from internal.tg_bot.keyboards.keyboard import (
    first_keyboard,
    second_keyboard,
    third_keyboard,
)
from internal.tg_bot.states.bot_states import MenuStates, SolveStates

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.set_state(MenuStates.main_menu)
    user_name = message.from_user.first_name
    await message.answer(
        f"Привет, {user_name}! 👋\n"
        "Я готов к работе. Нажми /help, чтобы посмотреть список команд.",
        reply_markup=first_keyboard,
    )


@router.message(F.text == "❓ Помощь")
@router.message(Command("help"))
async def cmd_help(message: Message, state: FSMContext):
    await state.set_state(MenuStates.commands_menu)
    await message.answer("Список доступных команд:", reply_markup=second_keyboard)


@router.message(F.text == "🧮 Генерация")
async def cmd_generator(message: Message):
    await message.answer("Выберите уровень сложности:", reply_markup=third_keyboard)


@router.message(F.text == "🔋 Лёгкий")
async def cmd_easy_generation(
    message: Message, state: FSMContext, application: Application
):
    task = application.generate_expression(difficult=Difficulty.EASY)

    await state.update_data(task=task, difficult=Difficulty.EASY)
    await state.set_state(SolveStates.waiting_for_answer)

    await message.answer(f"Пример: {task}\nНапиши ответ:")


@router.message(SolveStates.waiting_for_answer)
async def check_user_answer(
    message: Message, state: FSMContext, application: Application
):
    data = await state.get_data()
    task = data["task"]

    current_problem = task

    right_answer = application.solve_expression(
        current_problem, difficult=Difficulty.EASY
    )

    if message.text.strip() == str(right_answer):
        result_text = "✅ Верно!"
    else:
        result_text = f"❌ Неверно! Правильный ответ: {right_answer}"

    await message.answer(result_text)
    await state.clear()
