from lib.input import get_input

program = list(get_input(2026, 2).strip())

INSTRUCTIONS = "roygbv"


def distance_between(a, b):
    dist = INSTRUCTIONS.index(b) - INSTRUCTIONS.index(a)
    if dist <= 0:
        return len(INSTRUCTIONS) + dist
    return dist


# pre-computing all 6x6 distances for p2
DISTANCES = {a: {b: distance_between(a, b) for b in INSTRUCTIONS} for a in INSTRUCTIONS}


def get_max_distance_from(a):
    return max(DISTANCES[a].items(), key=lambda k: k[1])


def part1():
    dist = 0
    pos = INSTRUCTIONS[0]
    for step in program:
        dist += distance_between(pos, step)
        pos = step
    return dist


def part2():
    total_dist = 0
    pos = INSTRUCTIONS[0]
    while program:
        # emptying all program instruction and getting the farest each step
        dest, dist = get_max_distance_from(pos)
        if dest not in program:
            # removing from pre-computed dict when the destination is no longer reachable
            DISTANCES[pos].pop(dest)
            continue

        total_dist += dist
        pos = dest
        program.remove(dest)

    return total_dist
