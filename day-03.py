from pathlib import Path

data = [[idx for idx, x in enumerate(line) if x == "#"] for line in Path("./data/day-03.txt").read_text().splitlines()]

# %% Part 1
def count_squares(grid: list[list], rotation: bool = False) -> int:
    count = 0
    for nl, line in enumerate(grid[:len(grid)]):
        for idx, x1 in enumerate(line):
            for nl2, line2 in enumerate(grid[nl:nl + 1 if not rotation else len(grid)], start=nl):
                for x2 in line2:
                    dif = x2 - x1
                    ldif = nl2 - nl
                    if dif <= 0 or ldif < 0 or nl + dif >= len(grid) or nl + dif + ldif >= len(grid):
                        continue
                    if x1 - ldif in grid[nl + dif] and x2 - ldif in grid[nl + dif + ldif]:
                        count += 1
    return count


count_squares(data)

# %% Part 2
count_squares(data, rotation=True)
