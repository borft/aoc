from aoc import input, sorted_dict
import math

parts = {}

for line in input():
    id = int(line)
    if id not in parts:
        parts[id] = 0
    parts[id] += 1

print(
    math.prod(
        [v for v, c in sorted_dict(parts, reverse=True)[:3]]
        )
    )



parts = {}
for line in input():
    id = int(line)
    if id not in parts:
        parts[id] = 0
    parts[id] += 1

print(
    math.prod(
        [v for v, c in sorted_dict(parts)[:3]]
        )
    )
