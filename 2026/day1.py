from collections import Counter
from math import prod

from lib.input import get_input

lines = get_input(2026, 1).splitlines()
ids = Counter(map(int, lines))


def part1():
    top3 = ids.most_common(3)
    return prod([i[0] for i in top3])


def part2():
    bottom3 = ids.most_common()[-3:]
    return prod([i[0] for i in bottom3])
