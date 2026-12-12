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
from internal.tg_bot.states.bot_states import SolveStates

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user_name = message.from_user.first_name
    await message.answer(
        f"Привет, {user_name}! 👋\n"
        "Я готов к работе. Нажми /help, чтобы посмотреть список команд.",
        reply_markup=first_keyboard,
    )


@router.message(F.text == "❓ Помощь")
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Список доступных команд:", reply_markup=second_keyboard)


@router.message(F.text == "🧮 Генерация")
async def cmd_generator(message: Message):
    await message.answer("Выберите уровень сложности:", reply_markup=third_keyboard)


@router.message(F.text == "🔋 Лёгкий")
async def cmd_easy_generation(message: Message, state: FSMContext, application_easy: Application):
    for i in range(3):
        task = application_easy.generate_expression(difficult=Difficulty.EASY)
        await state.set_data({
            "difficult": Difficulty.EASY,
            "task": task
        })
        await message.answer(f"Решите пример: {task}")
        await state.set_state(SolveStates.waiting_for_answer)

@router.message(F.text == "⚡ Средний")
async def cmd_medium_generation(message: Message, state: FSMContext, application: Application):
    task = application.generate_expression(difficult=Difficulty.MEDIUM)
    await state.set_data({
        "difficult": Difficulty.MEDIUM,
        "task": task
    })
    await message.answer(f"Решите пример: {task}")
    await state.set_state(SolveStates.waiting_for_answer)


@router.message(F.text == "🔥 Сложный")
async def cmd_hard_generation(message: Message, state: FSMContext, application: Application):
    task = application.generate_expression(difficult=Difficulty.HARD)
    await state.set_data({
        "difficult": Difficulty.HARD,
        "task": task
    })
    await message.answer(f"Решите пример: {task}")
    await state.set_state(SolveStates.waiting_for_answer)


@router.message(SolveStates.waiting_for_answer)
async def check_user_answer(
    message: Message, state: FSMContext, application_easy: Application, application_medium: Application, application_hard: Application
):
    data = await state.get_data()
    task = data["task"]
    difficult = data["difficult"]
    current_problem = task

    if difficult == Difficulty.EASY:

        right_answer = application_easy.solve_expression(
            current_problem, difficult=difficult
        )

        if message.text.strip() == str(right_answer):
            result_text = "✅ Верно!"
        else:
            result_text = f"❌ Неверно! Правильный ответ: {right_answer}"

        await message.answer(result_text)
        await state.clear()

    elif difficult == Difficulty.MEDIUM:

        right_answer = application_medium.solve_expression(
            current_problem, difficult=difficult
        )

        if message.text.strip() == str(right_answer):
            result_text = "✅ Верно!"
        else:
            result_text = f"❌ Неверно! Правильный ответ: {right_answer}"

        await message.answer(result_text)
        await state.clear()

    else:

        right_answer = application_hard.solve_expression(
            current_problem, difficult=difficult
        )

        if message.text.strip() == str(right_answer):
            result_text = "✅ Верно!"
        else:
            result_text = f"❌ Неверно! Правильный ответ: {right_answer}"

        await message.answer(result_text)
        await state.clear()
