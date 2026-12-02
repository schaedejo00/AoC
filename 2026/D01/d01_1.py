from operator import mul
from collections import Counter
from functools import reduce

from AoCInputHelper import get_input

#prepare input
input_data: list[int] = [int(x) for x in get_input(2026, 1).split('\n')]
counter: Counter[int] = Counter(input_data)

amount: int = 3
most_common: list[tuple[int, int]] = counter.most_common(amount)
least_common: list[tuple[int, int]] = counter.most_common()[-amount:]


print("mult-most_common:", reduce(mul, [ids[0] for ids in most_common], 1))

print("mult-least_common:", reduce(mul, [ids[0] for ids in least_common], 1))
