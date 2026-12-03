from AoCInputHelper import get_input

def get_steps(start:str, end:str, pattern:str="roygbvroygbv") -> int:
    start_index: int = pattern.index(start)
    end_index: int = pattern[start_index+1:].index(end)
    return end_index + 1



#prepare input
input_data: str = get_input(2026, 2)
last: str = "r"
steps: int = 0

for next in input_data:

    steps += get_steps(last, next)
    print(last, next, steps)
    last = next

print("steps:", steps)


