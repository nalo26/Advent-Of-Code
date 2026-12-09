from lib.consts import DIR_CROSS
from lib.input import get_input
from lib.map import Map

lines = get_input(2026, 9)
# lines = get_input(True, 9)

U, R, D, L = (0, 1, 2, 3)
OPPOSITE = (D, L, U, R)
# Tiles -> Neighbors
CONNECTIONS = {
    #     U  R  D  L
    "#": (0, 0, 0, 0),
    "|": (1, 0, 1, 0),
    "-": (0, 1, 0, 1),
    "F": (0, 1, 1, 0),
    "7": (0, 0, 1, 1),
    "L": (1, 1, 0, 0),
    "J": (1, 0, 0, 1),
    ".": (1, 1, 1, 1),
}
REVERSE = {con: val for val, con in CONNECTIONS.items()}
PIPES = list("|-F7LJ")

# Neighbors -> Tiles
# POINTS_BACK[t][d] = 1 iff a tile t sitting at offset d connects back toward us.
POINTS_BACK = {t: tuple(conns[o] for o in OPPOSITE) for t, conns in CONNECTIONS.items()}
POINTS_BACK["."] = (0, 0, 0, 0)


PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def calculate_print_time(map: Map):
    value = 0
    for pos, tile in map:
        value += PRINT_TIME.get(tile, 0) * (1 + pos.y + (pos.x * 1000))
    return value


def decides_trace(neighbors: list[str]):
    incoming = tuple(POINTS_BACK[n][d] for d, n in enumerate(neighbors))
    tile = REVERSE.get(incoming)
    if tile in PIPES:
        return tile
    loose = tuple(CONNECTIONS[n][OPPOSITE[d]] for d, n in enumerate(neighbors))
    return REVERSE.get(loose, ".")


def repair_p1(map: Map):
    while True:
        map_copy = map.copy()
        for pos, tile in map_copy:
            if tile != ".":
                continue
            neighs = [map_copy[to_check] if map_copy.is_in_bounds(to_check := pos + dir) else "#" for dir in DIR_CROSS]
            map[pos] = decides_trace(neighs)
        if map == map_copy:
            # no changes this round
            break


def repair_p2(map: Map):
    pass  # ahah lol no.


def print_map(map: Map):
    print(
        str(map)
        .replace("#", "█")
        .replace(".", " ")
        .replace("-", "─")
        .replace("|", "│")
        .replace("F", "┌")
        .replace("7", "┐")
        .replace("L", "└")
        .replace("J", "┘")
    )


def part1():
    map = Map(lines)
    repair_p1(map)
    return calculate_print_time(map)


def part2():
    map = Map(lines)
    repair_p1(map)
    repair_p2(map)
    return calculate_print_time(map)
