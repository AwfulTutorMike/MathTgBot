from asyncio import run

from internal.application.application import Application
from internal.domain.model.value_object import Difficulty
from internal.domain.service.generators.arithmetic_generator import ArithmeticGenerator
from internal.domain.service.solvers.simple_solver import SimpleSolver
from internal.tg_bot.bot import bot, dp
from internal.tg_bot.handlers.commands import router


async def main():
    ag = ArithmeticGenerator(1, 30)
    ag.set_operations(difficulty=Difficulty.EASY, operators=["+", "-", "*", "/"])
    sl = SimpleSolver(difficult=Difficulty.EASY)
    dp["application"] = Application(ag, sl)
    dp.include_router(router)  # Добавление роуторов
    await dp.start_polling(bot)  # Запуск бота


run(main())
