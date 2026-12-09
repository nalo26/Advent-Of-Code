from lib.input import get_input

lines = get_input(2026, 8).splitlines()


def part1():
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1]) - 1  # 0-based index
    length = int(lines[2].split(": ")[1])
    pwd = seed
    n = 0
    while len(pwd) < start + length:
        pwd += pwd[n : (n + 1) + n][::-1]
        n += 1
    return pwd[start : start + length]


def part2():
    pass
