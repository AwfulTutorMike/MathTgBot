from abc import ABC, abstractmethod

from internal.domain.model.value_object import Difficulty

class Solver(ABC):
    def __init__(self, start_range: int, end_range: int):
        pass

    def _search_private_op(self, difficulty: Difficulty):
        pass

    @abstractmethod
    def solve(self, difficulty: Difficulty) -> str:
        pass
