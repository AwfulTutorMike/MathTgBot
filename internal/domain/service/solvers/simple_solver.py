"""
2 + 7 * 3 + 4 / 2 - 6
1 + 2 + 3 + 4 * 5 + 6 - 7
1 + 2 + 3 + 20 + 6 - 7

"""

from internal.domain.model.value_object import Difficulty


class SimpleSolver:
    def __init__(self, difficult: Difficulty):
        self.difficult = difficult

    def solve(self, problem: str, difficult: Difficulty) -> str:
        problem = problem.split()
        problem = self._search_private_op(problem)

        result = float(problem[0])
        for i in range(1, len(problem), 2):
            if problem[i] == "+":
                result += float(problem[i + 1])
            elif problem[i] == "-":
                result -= float(problem[i + 1])

        if result.is_integer():
            return str(int(result))
        return str(round(result, 2))

    def _search_private_op(self, ask: list[str]) -> list[str]:
        i = 1
        while i < len(ask):
            if ask[i] == "*":
                left = int(ask[i - 1])
                right = int(ask[i + 1])
                ask = ask[: i - 1] + [str(left * right)] + ask[i + 2 :]
            elif ask[i] == "/":
                left = int(ask[i - 1])
                right = int(ask[i + 1])
                if self.difficult != Difficulty.HARD:
                    result = left // right
                else:
                    temp = round(left / right, 2)
                    if temp.is_integer():
                        result = int(temp)
                    else:
                        result = temp
                ask = ask[: i - 1] + [str(result)] + ask[i + 2 :]
            else:
                i += 2
        return ask
