from collections import Counter, defaultdict
from operator import countOf
from typing import List, Tuple

from AoCInputHelper import get_input, get_grid
from ArrayTools import get_index_of_max

#prepare input

input_data: List[List[int]] = [
        [int(x) for x in row]
        for row in get_input(2025, 3).splitlines()
    ]
#with open('example.txt') as f:
#    input_data: List[List[int]] = [
#        [int(x) for x in row]
#        for row in f.read().splitlines()
#    ]

max_batteries: list[int] = []
for row in input_data:
    start_index = 0
    max_battery = []
    for i in range(12):
        potential_batteries = row[start_index + i : None if i == 11 else -(11 - i)]
        offset = get_index_of_max(potential_batteries)
        max_battery.append(potential_batteries[offset])
        start_index = start_index + offset

    max_batteries.append(int(''.join(map(str, max_battery))))
    print(max_battery)

print(max_batteries, sum(max_batteries))
