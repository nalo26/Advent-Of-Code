import re

from z3 import Real, Solver, sat

from lib.input import get_input
from lib.map import Position

lines = get_input(2026, 7).splitlines()

INSTRUCTIONS = {s[0]: " ".join(s[1:]) for line in lines if (s := line.split())}


def solve_recursive(step) -> Position:
    inst = INSTRUCTIONS[step].split()
    if "at" in inst:
        return Position.from_tuple(tuple(map(int, inst[2].split(","))))
    if "from" in inst:
        return solve_recursive(inst[-1]) + Position.from_tuple(tuple(map(int, inst[1].split(","))))
    if "between" in inst:
        return solve_recursive(inst[2]).between(solve_recursive(inst[-1]))


def solve_z3(target):
    coords = {}
    s = Solver()

    def var(label):
        if label not in coords:
            # For SOME reason, it gives the wrong result with Int
            coords[label] = (Real(f"{label}_x"), Real(f"{label}_y"))
        return coords[label]

    for line in lines:
        if m := re.match(r"^(\w+) is at (-?\d+),(-?\d+)$", line):
            vx, vy = var(m.group(1))
            s.add(vx == int(m.group(2)), vy == int(m.group(3)))
        elif m := re.match(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$", line):
            vx, vy = var(m.group(1))
            rx, ry = var(m.group(4))
            s.add(vx == rx + int(m.group(2)), vy == ry + int(m.group(3)))
        elif m := re.match(r"^(\w+) is between (\w+) and (\w+)$", line):
            vx, vy = var(m.group(1))
            ax, ay = var(m.group(2))
            bx, by = var(m.group(3))
            s.add(vx == (ax + bx) / 2, vy == (ay + by) / 2)

    assert s.check() == sat
    model = s.model()
    xv, yv = var(target)
    return (model.eval(xv), model.eval(yv))


def part1():
    pos = solve_recursive("SHOVEL")
    return f"{pos.x},{pos.y}"


def part2():
    # Initial recursivity wasn't working for this one as X
    # is not defined anywhere, and is only a constraints to
    # others variables, so z3 solver was the only way.
    x, y = solve_z3("X")
    return f"{x},{y}"
