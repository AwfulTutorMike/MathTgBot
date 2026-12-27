import pytest

from internal.domain.model.value_object import Difficulty

try:
    from internal.domain.service.solvers.simple_solver import SimpleSolver
except ImportError:
    print("!!! ОШИБКА ИМПОРТА !!!")
    print("Убедитесь, что путь к модулю SimpleSolver указан верно.")
    raise


# =========================================================
# ФИКСТУРЫ
# =========================================================


@pytest.fixture
def solver() -> SimpleSolver:
    """Создает экземпляр SimpleSolver с уровнем сложности EASY."""
    return SimpleSolver(difficult=Difficulty.EASY)


@pytest.fixture
def hard_solver() -> SimpleSolver:
    """Создает экземпляр SimpleSolver с уровнем сложности HARD."""
    return SimpleSolver(difficult=Difficulty.HARD)


# =========================================================
# ТЕСТЫ К КЛАССУ SIMPLE SOLVER
# =========================================================

@pytest.mark.skip(reason="Ошибка в другой ветке")
class TestSimpleSolver:
    # -------------------------------------------------------------
    # ТЕСТЫ _search_private_op (Поиск и замена операции)
    # -------------------------------------------------------------

    def test_search_private_op_1(self, solver: SimpleSolver):
        problem = ["1", "+", "2", "+", "3", "+", "4", "*", "5", "+", "6"]
        expected = ["1", "+", "2", "+", "3", "+", "20", "+", "6"]
        assert solver._search_private_op(problem) == expected

    def test_search_private_op_2(self, solver: SimpleSolver):
        problem = ["2", "+", "7", "*", "3", "+", "4", "/", "2", "-", "6"]
        expected = ["2", "+", "21", "+", "2", "-", "6"]
        assert solver._search_private_op(problem) == expected

    def test_search_multiplication(self, solver: SimpleSolver):
        """Тест успешного поиска и замены умножения."""
        problem = ["5", "*", "10"]
        expected = ["50"]
        assert solver._search_private_op(problem) == expected

    def test_search_division(self, solver: SimpleSolver):
        """Тест успешного поиска и замены деления."""
        problem = ["9", "/", "3"]
        expected = ["3"]
        assert solver._search_private_op(problem) == expected

    def test_search_non_eligible_operation(self, solver: SimpleSolver):
        """Тест случая, когда в выражении нет умножения и деления."""
        problem = ["1", "+", "2", "-", "3"]
        expected = ["1", "+", "2", "-", "3"]
        assert solver._search_private_op(problem) == expected

    def test_search_division_hard_mode(self, hard_solver: SimpleSolver):
        """Тест деления с остатком на уровне HARD."""
        problem = ["5", "/", "2"]
        expected = ["2.5"]
        assert hard_solver._search_private_op(problem) == expected

    # -------------------------------------------------------------
    # ТЕСТЫ solve (Полное вычисление строкового выражения)
    # -------------------------------------------------------------

    def test_solve_example_1(self, solver: SimpleSolver):
        assert solver.solve("2 + 7 * 3 + 4 / 2 - 6") == "19"

    def test_solve_example_2(self, solver: SimpleSolver):
        assert solver.solve("1 + 2 + 3 + 4 * 5 + 6 - 7") == "25"

    def test_solve_easy_integer_division(self, solver: SimpleSolver):
        assert solver.solve("5 / 2 + 3") == "5"

    def test_solve_hard_float_division(self, hard_solver: SimpleSolver):
        assert hard_solver.solve("5 / 2 + 3") == "5.5"

    def test_solve_negative_result(self, solver: SimpleSolver):
        assert solver.solve("2 - 10 + 3") == "-5"
