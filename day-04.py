from pathlib import Path

data = Path("./data/day-04.txt").read_text().strip()


# %% Part 1 & 2
def works(barcode: str, p: int) -> bool:
    return all(len(set(barcode[start::p]) - {"?"}) <= 1 for start in range(p))


def fewest(barcode: str) -> int:
    return next(p for p in range(1, len(barcode) + 1) if works(barcode, p))


print("Part 1:", sum(fewest(line) for line in data.splitlines()))
print("Part 2:", fewest(data.replace("\n", "")))
