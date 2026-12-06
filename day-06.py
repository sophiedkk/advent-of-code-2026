from collections import defaultdict, Counter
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
print(f"The middle is light: {grid[middle][middle]}")


def orientations(delta_x, delta_y):
    return [(delta_x, delta_y), (-delta_y, delta_x), (-delta_x, -delta_y), (delta_y, -delta_x),  # rotations
            (-delta_x, delta_y), (delta_y, delta_x), (delta_x, -delta_y), (-delta_y, -delta_x)]  # mirrored


pos = {light: (x, y) for y, row in enumerate(grid) for x, light in enumerate(row)}
target = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

rel_positions = {light: (x - pos["1"][0], y - pos["1"][1]) for light, (x, y) in pos.items()}
rel_targets = {light: (x - target["1"][0], y - target["1"][1]) for light, (x, y) in target.items()}

rotations = []
for light in ["2", "3"]:
    dx, dy = rel_positions[light]
    candidates = orientations(dx, dy)  # mirrored
    for index, candidate in enumerate(candidates):
        if candidate == rel_targets[light]:
            rotations.append(index)

(orientation, _), = Counter(rotations).most_common(1)
dx, dy = orientations(*rel_positions["2026"])[orientation]
answer = (target["1"][0] + dx, target["1"][1] + dy)
print(f"The new location is at point: {answer}")
