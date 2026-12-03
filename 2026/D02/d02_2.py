from AoCInputHelper import get_input

def get_steps(start:str, end:str, pattern:str="roygbvroygbv") -> int:
    start_index: int = pattern.index(start)
    end_index: int = pattern[start_index+1:].index(end)
    return end_index + 1



#prepare input
input_data: str = get_input(2026, 2)
#input_data: str = "roygbvroygbvroygbv"

rang: dict[str, int] = {"r":6, "v":5, "b":4, "g":3, "y":2, "o":1}
input_data = sorted(input_data, reverse=True, key=rang.__getitem__)
last: str = "r"
steps: int = 0

for next in input_data:

    steps += get_steps(last, next)
    print(last, next, steps)
    last = next

print("steps:", steps)


