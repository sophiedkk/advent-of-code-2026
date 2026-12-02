from math import prod
from pathlib import Path

data = [int(_id) for _id in Path("./data/day-01.txt").read_text().splitlines()]

#%% Part 1
prod(count[0] for count in sorted([(_id, data.count(_id)) for _id in set(data)], key=lambda x: x[1])[:3])

#%% Part 2
prod(count[0] for count in sorted([(_id, data.count(_id)) for _id in set(data)], key=lambda x: x[1])[-3:])
