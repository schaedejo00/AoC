from collections import Counter, defaultdict
from operator import countOf
from typing import List, Tuple

from AoCInputHelper import get_input, get_grid

#prepare input
grid: dict[tuple[int, int], str]
nr: int
nc: int
grid, nr, nc = get_grid(get_input(2025, 3))
#with open('example.txt') as f:
#    grid, nr, nc = get_grid(f.read())



result: List[int] = []
for row in range(nr):
    maxBattery: int = 0
    for i in range(nc):
        for j in range(i+1, nc):
            maxBattery = max(maxBattery, int(grid[row, i] + grid[row, j]))
    result.append(maxBattery)

print(result, sum(result))


