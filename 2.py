import sys
from collections import defaultdict


def mod6(a: int) -> int:
    result = a % 6
    if a == 0: result = 6
    return result

positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

part = int(sys.stdin.readline().strip())
if part not in (1, 2): exit(1)
instruction = sys.stdin.readline().strip()

current_position = 'r'
distance = 0

if part == 1:
    for char in instruction:
        to_travel = mod6(positions[char] - positions[current_position])
        distance += to_travel
        current_position = char

if part == 2:
    steps = defaultdict(int)
    for char in instruction:
        steps[char] += 1
    while sum(steps.values()) > 0:
        for k in sorted(steps.keys(), key=lambda x: -mod6(positions[x] - positions[current_position])):
            if steps[k] > 0:
                distance += mod6(positions[k] - positions[current_position]) + 6 * (steps[k] - 1)
                steps[k] = 0
                current_position = k
                break


print(distance)
