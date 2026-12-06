from collections import defaultdict
from pathlib import Path

data = Path("./data/day-06.txt").read_text().strip().splitlines()

neighbours: dict[str, set[str]] = defaultdict(set)
for line in data:
    left, right = line.split("-")
    for n in right.split(","):
        neighbours[left].add(n)  # hits multiple times but saves a line :O
        neighbours[n].add(left)

# %% Part 1: using corner BFS
order = [n for n, connections in neighbours.items() if len(connections) == 2]  # Start with corners only
seen = set(order)
for n in order:  # Corner BFS
    for m in neighbours[n] - seen:
        seen.add(m)
        order.append(m)
print(f"The middle can be found at {order[-1]}")

# %% Part 1 & 2: by drawing the grid
current_light = next(n for n, connections in neighbours.items() if len(connections) == 2)  # take a corner
first_row = [current_light]
placed = {current_light}
while True:  # Create first row
    next_light = next(n for n in neighbours[current_light] - placed if len(neighbours[n]) < 4)
    first_row.append(next_light)
    placed.add(next_light)
    current_light = next_light
    if len(neighbours[next_light]) == 2:  # corner found
        break

grid = [first_row]
while len(placed) < len(neighbours):  # All next lights can simply be placed cause only one connection is left
    new_row = []
    for n in grid[-1]:
        (below,) = neighbours[n] - placed
        new_row.append(below)
    placed.update(new_row)
    grid.append(new_row)

middle = len(grid) // 2
print(f"Part 1: The middle is light number {grid[middle][middle]}")


def turned(dx, dy):
    return [(dx, dy), (-dy, dx), (-dx, -dy), (dy, -dx),  # rotations
            (-dx, dy), (dy, dx), (dx, -dy), (-dy, -dx)]  # mirrored


positions = {n: (x, y) for y, row in enumerate(grid) for x, n in enumerate(row)}
targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

rel_positions = {n: (x - positions["1"][0], y - positions["1"][1]) for n, (x, y) in positions.items()}
rel_targets = {n: (x - targets["1"][0], y - targets["1"][1]) for n, (x, y) in targets.items()}

orientation = next(
    i for i in range(8)
    if all(turned(*rel_positions[n])[i] == rel_targets[n] for n in ("2", "3"))
)
delta_x, delta_y = turned(*rel_positions["2026"])[orientation]
answer = (targets["1"][0] + delta_x, targets["1"][1] + delta_y)
print(f"Part 2: The new location is at point {answer}")
