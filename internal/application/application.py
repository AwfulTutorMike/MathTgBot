from internal.domain.model.value_object import Difficulty
from internal.domain.service.generators.generator import Generator
from internal.domain.service.solvers.simple_solver import SimpleSolver


class Application:
    def __init__(self, generator: Generator, solver: SimpleSolver):
        self._generator = generator
        self._solver = solver

    def generate_expression(self, difficult: Difficulty) -> str:
        return self._generator.generate(difficult)

    def solve_expression(self, expression: str, difficult: Difficulty):
        return self._solver.solve(expression, difficult=difficult)
