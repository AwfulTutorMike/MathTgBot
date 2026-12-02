from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

first_keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="❓ Помощь")]],
    resize_keyboard=True,
    one_time_keyboard=True,
)


second_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🧮 Генерация"),
            KeyboardButton(text="✍️ Решить пример"),
        ],
        [
            KeyboardButton(text="🔙 Назад"),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
)

third_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🔋 Лёгкий"),
            KeyboardButton(text="⚡ Средний"),
            KeyboardButton(text="🔥 Сложный"),
        ],
        [KeyboardButton(text="🔙 Назад")],
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
)
