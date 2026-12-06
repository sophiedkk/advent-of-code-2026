from collections import deque
from pathlib import Path

commands = Path("./data/day-05.txt").read_text().strip()[1:-1].split("] [")


def press(number: int, operation: str) -> int:  # I know I should parse the instructions first but that costs lines ok?!
    if operation.isdigit():
        return int(str(number) + operation)
    if operation.startswith("*"):
        return number * int(operation[1:])
    if operation.startswith("/"):
        return number // int(operation[1:])
    if "->" in operation:
        return int(str(number).replace(*operation.split("->")))
    if operation == "oct":
        return int(oct(number)[2:])
    if operation == "bksp":
        return int(str(number)[:-1] or "0")
    raise ValueError(f"Unknown operation: {operation}")


distances = {0: 0}
queue = deque([0])
while queue:
    num = queue.popleft()
    for op in commands:
        new = press(num, op)
        if new < 10_000 and new not in distances:
            distances[new] = distances[num] + 1
            queue.append(new)

print(f"Part 1: {sum(n for n, d in distances.items() if d <= 3)}")
print(f"Part 2: {sum(distances)}")
