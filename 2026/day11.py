import re
from operator import __gt__, __lt__, add, sub

from lib.input import get_input

lines = get_input(2026, 11).splitlines()
# lines = get_input(True, 11).splitlines()

reg = re.compile(r"acc = (acc|-?\d+) ([+-]) (acc|-?\d+)(?: if acc ([<>]) (-?\d+))?")
op = {"+": add, "-": sub, ">": __gt__, "<": __lt__}


def part1():
    acc = 2026
    for line in lines:
        # parsing
        m = reg.match(line)
        op1, calc, op2, *other = m.groups()
        op1 = acc if op1 == "acc" else int(op1)
        calc = op.get(calc)
        op2 = acc if op2 == "acc" else int(op2)
        cond = op.get(other[0])(acc, int(other[1])) if other[0] else True

        # computing
        if cond:
            acc = calc(op1, op2)

    return acc


def part2():
    pass
