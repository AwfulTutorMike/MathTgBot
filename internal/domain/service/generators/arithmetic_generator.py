from random import choice, randint

from internal.domain.model.errors import DifficultAlreadySetError, DifficultNotSetError
from internal.domain.model.value_object import Difficulty
from internal.domain.service.generators.generator import Generator


class ArithmeticGenerator(Generator):
    def __init__(self, start_range: int, end_range: int):
        super().__init__(start_range, end_range)

        self.start_range = start_range
        self.end_range = end_range
        self.operations: dict[Difficulty, list[str]] = {}

    def set_operations(self, difficulty: Difficulty, operators: list[str]):
        if difficulty in self.operations:
            raise DifficultAlreadySetError("This difficulty operators already set")

        self.operations[difficulty] = operators

    def generate(self, difficulty: Difficulty) -> str:
        if difficulty not in self.operations:
            raise DifficultNotSetError("This difficulty operators not set")

        if difficulty == Difficulty.EASY:
            count = 3
        elif difficulty == Difficulty.MEDIUM:
            count = 5
        elif difficulty == Difficulty.HARD:
            count = 8
        else:
            count = 3

        last_num = randint(self.start_range, self.end_range)
        expression = str(last_num)

        for i in range(count - 1):
            op = choice(self.operations[difficulty])

            if difficulty == Difficulty.EASY and op == "*":
                next_num = randint(self.start_range, self.start_range + 10)
            elif difficulty == Difficulty.MEDIUM and op == "*":
                next_num = randint(self.start_range, self.start_range + 20)
            else:
                next_num = randint(self.start_range, self.end_range)

            while op == "/" and (
                    next_num == 0
                    or (difficulty != Difficulty.HARD and last_num % next_num != 0)
            ):
                next_num = randint(self.start_range, self.end_range)

            expression += f" {op} {next_num}"
            last_num = next_num

        return expression
