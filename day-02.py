from pathlib import Path

data = Path("./data/day-02.txt").read_text()

# %% Part 1
def calculate_distance(instructions: str) -> int:
    pattern = {letter: number for number, letter in enumerate("roygbv")}
    instr = "r" + instructions
    return sum(dif if (dif := pattern[new] - pattern[now]) > 0 else 6 + dif  for now, new in zip(instr[:-1], instr[1:]))


calculate_distance(data)

# %% Part 2
calculate_distance("".join([i * data.count(i) for i in "rvbgyo"]))
