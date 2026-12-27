from internal.domain.model.errors import DifficultNotSetError
from internal.domain.model.value_object import Difficulty
from internal.domain.service.generators.arithmetic_generator import ArithmeticGenerator

gen = ArithmeticGenerator(1, 10)
try:
    gen.generate(Difficulty.EASY)
    assert False
except DifficultNotSetError:
    pass

gen.set_operations(Difficulty.EASY, ["+", "-"])
for _ in range(20):
    result = gen.generate(Difficulty.EASY)
    parts = result.split()
    assert len(parts) == 3

    left, op, right = int(parts[0]), parts[1], int(parts[2])
    assert 1 <= left <= 10
    assert 1 <= right <= 10
    assert op in ["+", "-"]

gen.set_operations(Difficulty.MEDIUM, ["/"])
for _ in range(20):
    result = gen.generate(Difficulty.MEDIUM)
    left, op, right = result.split()
    left, right = int(left), int(right)
    assert op == "/"
    assert right != 0
    assert left % right == 0

gen_hard = ArithmeticGenerator(0, 10)
gen_hard.set_operations(Difficulty.HARD, ["/"])
for _ in range(20):
    result = gen_hard.generate(Difficulty.HARD)
    left, op, right = result.split()
    right = int(right)
    assert op == "/"
    assert right != 0
