from pathlib import Path

data = Path("./data/day-02.txt").read_text()

# %% Part 1
def calculate_distance(instructions: str, base_order: str = "roygbv") -> int:
    pattern = {letter: number for number, letter in enumerate(base_order)}
    instr = base_order[0] + instructions  # We always start on "r" by default or the first in line
    return sum(dif if (dif := pattern[new] - pattern[now]) > 0 else 6 + dif  for now, new in zip(instr[:-1], instr[1:]))


calculate_distance(data)

# %% Part 2
calculate_distance("".join([i * data.count(i) for i in "rvbgyo"]))
