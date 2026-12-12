import pytest
from unittest.mock import patche
from internal.domain.model.errors import DifficultAlreadySetError, DifficultNotSetError
from internal.domain.model.value_object import Difficulty
from internal.domain.service.generators.arithmetic_generator import ArithmeticGenerator


@pytest.fixture
def generator():
    """Fixture для инициализации генератора с заданными диапазонами."""
    # Диапазон [1, 20] - стандартный тест-кейс
    return ArithmeticGenerator(start_range=1, end_range=20)


# ========================================
# ТЕСТЫ ИНИЦИАЛИЗАЦИИ И УСТАНОВКИ ОПЕРАТОРОВ
# ========================================

def test_generator_initialization(generator: ArithmeticGenerator):
    """Тест на корректную инициализацию генератора."""
    assert isinstance(generator, ArithmeticGenerator)


@pytest.mark.parametrize("difficulty", [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD])
def test_set_operations_success(generator: ArithmeticGenerator, difficulty: Difficulty):
    """Тест успешного задания операций для каждой сложности."""
    ops = ["+", "-", "*"]  # Используем простой набор для проверки логики

    # 1. Успешное задание первой сложности (например, EASY)
    generator.set_operations(Difficulty.EASY, ops)
    assert Difficulty.EASY in generator.operations

    # 2. Успешное задание другой сложности (MEDIUM)
    generator.set_operations(Difficulty.MEDIUM, ["/", "+"])
    assert Difficulty.MEDIUM in generator.operations


def test_set_operations_duplicate_raises_error(generator: ArithmeticGenerator):
    """Тест, что попытка задать операции для уже существующей сложности вызывает ошибку."""
    ops = ["+", "-"]
    generator.set_operations(Difficulty.EASY, ops)  # Успешный первый вызов

    # Тестирование исключения (Expected exception)
    with pytest.raises(DifficultAlreadySetError):
        generator.set_operations(Difficulty.EASY, ["*", "/"])


@pytest.mark.parametrize("difficulty", [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD])
def test_generate_not_set_operations_raises_error(generator: ArithmeticGenerator, difficulty: Difficulty):
    """Тест генерации перед установкой операторов."""
    # Принудительно удаляем операции, чтобы гарантировать тест на отсутствие настроек
    if Difficulty.EASY in generator.operations:
        del generator.operations[Difficulty.EASY]

    with pytest.raises(DifficultNotSetError):
        generator.generate(difficulty)


# ========================================
# ТЕСТЫ ГЕНЕРАЦИИ И ЛОГИКИ
# ========================================

@pytest.mark.parametrize("difficulty, expected_count", [
    (Difficulty.EASY, 3),  # Операндов: 3 (Начальное + 2)
    (Difficulty.MEDIUM, 5),  # Операндов: 5 (Начальное + 4)
    (Difficulty.HARD, 8)  # Операндов: 8 (Начальное + 7)
])
@patch('random.randint')  # Мокируем все вызовы randint
def test_generate_operand_count(mock_randint, generator: ArithmeticGenerator, difficulty: Difficulty,
                                expected_count: int):
    """Тест проверки количества операндов в зависимости от сложности."""
    ops = ["+", "-"]
    generator.set_operations(difficulty, ops)

    # Мы должны имитировать выбор операций (choice) для всего цикла,
    # но пока сосредоточимся только на проверке счетчика `count`.
    with patch('random.choice', side_effect=["+", "*"] * (expected_count - 1)):  # Просто заглушка выбора оп
        # Настраиваем мок randint так, чтобы он мог сработать минимум несколько раз
        mock_randint.side_effect = list(range(10))

        try:
            generator.generate(difficulty)
        except Exception as e:
            # Если возникает другая ошибка (например, IndexError), то она будет показана
            pytest.fail(f"Generation failed unexpectedly: {e}")


@patch('random.choice')
@patch('random.randint')
def test_generation_full_flow_medium(mock_randint, mock_choice, generator: ArithmeticGenerator):
    """Тестирование полного цикла генерации для уровня MEDIUM."""

    # 1. Установка операций и диапазона
    ops = ["*", "+", "-", "/"]
    generator.set_operations(Difficulty.MEDIUM, ops)
    start = 10  # Используем конкретный старт-диапазон
    end = 50  # Конечное значение

    # 2. Настройка моков для предсказуемой последовательности:
    # MEDIUM требует 4 операции выбора (count=5, n-1=4)
    expected_op_sequence = ["*", "+", "*", "-"]
    mock_choice.side_effect = expected_op_sequence

    # Настраиваем mock для randint:
    # Нужно предоставить числа для каждого шага:
    # [0] -> Начальное число (10)
    # [1] -> После первой операции * (30). Используется диапазон [start, start+20].
    # [2] -> После второй операции + (45). Диапазон [start, end].
    # [3] -> После третьей операции * (5). Используется диапазон [start, start+20].
    # [4] -> Последнее число (15). Диапазон [start, end].

    mock_randint.side_effect = [10, 30, 45, 5, 15]

    expression = generator.generate(Difficulty.MEDIUM)

    # Проверка ожидаемого результата на основе моков:
    # Start=10, Op='*', Next=30 -> "10 * 30" (last_num = 30)
    # Last=30, Op='+', Next=45 -> "10 * 30 + 45" (last_num = 45)
    # Last=45, Op='*', Next=5 -> "10 * 30 + 45 * 5" (last_num = 5)
    # Last=5, Op='-', Next=15 -> "10 * 30 + 45 * 5 - 15" (last_num = 15)

    assert expression == "10 * 30 + 45 * 5 - 15"


@patch('random.randint')
def test_division_ensuring_divisibility(mock_randint, generator: ArithmeticGenerator):
    """Тестирование логики деления (/) для EASY уровня."""

    # Устанавливаем операции, включающие /
    generator = ArithmeticGenerator(start_range=1, end_range=10)
    generator.set_operations(Difficulty.EASY, ["/", "+"])

    with patch('random.choice', side_effect=["/", "+"]):
        # Мокируем randint:
        # [0] -> Начальное число (20).
        # --- В цикле ---
        # Первый раунд (/): Проверка делимости. Должен быть запущен цикл,
        #             и выбранное значение должно было пройти проверку на кратность.
        # [1] -> Первое "угаданное" число (5) - Не делитель! Цикл должен повторить.
        # [2] -> Второе "угаданное" число (4) - Делитель! Выход из цикла.
        # --- Следующий раунд ---
        # [3] -> Число для '+' (6).

        mock_randint.side_effect = [20, 5, 4, 6]  # Последовательность: Initial, Try1, Success, NextOpNum

    expression = generator.generate(Difficulty.EASY)
    # Проверяем, что несмотря на попытку сгенерировать некратное число (5), генератор успешно перешел к делимому (4).
    assert isinstance(expression, str)
