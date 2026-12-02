from collections import Counter, defaultdict
from operator import countOf
from typing import List, Tuple

from AoCInputHelper import get_input, get_grid

#prepare input
grid: dict[tuple[int, int], str]
nr: int
nc: int
grid, nr, nc = get_grid(get_input(2025, 2))
#with open('example.txt') as f:
#    grid, nr, nc = get_grid(f.read())
