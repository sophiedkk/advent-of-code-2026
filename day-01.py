from math import prod
from pathlib import Path

data = [int(_id) for _id in Path("./data/day-01.txt").read_text().splitlines()]

#%% Part 1
prod([_id[0] for _id in sorted({_id: data.count(_id) for _id in set(data)}.items(), key=lambda item: item[1])][:3])

#%% Part 2
prod([_id[0] for _id in sorted({_id: data.count(_id) for _id in set(data)}.items(), key=lambda item: item[1])][-3:])
