import os
import requests


# Base URL for Advent of Code inputs
BASE_URL:str = "https://adventofcode.com/{}/day/{}/input"

# Get session cookie from environment variable
session_cookie:str = os.getenv("AOC_SESSION")

CORNERS: list[int] = [(0, 0), (0, 1), (1, 0), (1, 1)]
DIRS: dict[chr, int] = {'N':0, 'E':1, 'S':2, 'W':3} #N, E, S, W

# Function to fetch input for a specific year and day
def get_input(year: int, day: int) -> str:
    try:
        return open("input").read()
    except FileNotFoundError:

        url = BASE_URL.format(year, day)
        cookies = {"session": open("../../session-key").read().strip()}

        # Make a request
        response = requests.get(url, cookies=cookies)

        if response.status_code == 200:
            return response.text.rstrip()
        else:
            return f"Error fetching input: {response.status_code}"



def get_grid(inp: str) -> tuple[dict[tuple[int, int], str], int, int]:
    """
       Parse a multiline string into a sparse grid representation.

       Converts a string where rows are separated by newlines into a dictionary
       mapping (row, col) coordinate tuples to their corresponding characters.
       Assumes all rows have equal length (uses first row to determine column count).

       Args:
           inp: Multiline string representing the grid (rows separated by '\\n')

       Returns:
           tuple[dict[tuple[int, int], str], int, int]:
               - grid: Dictionary with (r, c) -> char mappings
               - nr: Number of rows
               - nc: Number of columns (length of first row)

       Example:
           > grid, nr, nc = get_grid("ab\\nc")
           > grid[(0, 0)]  # 'a'
           > (nr, nc)      # (2, 2)
       """
    grid: dict[tuple[int, int], str] = dict()
    inp = inp.split('\n')
    for r, row in enumerate(inp):
        for c, cell in enumerate(row):
            grid[r, c] = cell
    nr = len(inp)
    nc = len(inp[0])
    return grid, nr, nc


def remove_entries_by_value(dictionary, value_to_remove):
    return {key: val for key, val in dictionary.items() if val != value_to_remove}


def is_on_grid(location: tuple[int, int], row_count: int, col_count: int) -> bool:
    return True if 0 <= location[0] < row_count and 0 <= location[1] < col_count else False

# Example usage
# year = 2024
# day = 3
# input_data = fetch_input(year, day)
# print(input_data)
