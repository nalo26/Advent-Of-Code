from lib.input import get_input
from lib.map import Map, Position

lines = get_input(2026, 3)
map = Map(lines)


def part1():
    squares = 0
    for pos in map.find_all("#"):
        for offset in range(1, map.width - min(pos.x, pos.y)):
            seek = [(0, offset), (offset, 0), (offset, offset)]
            corners = [map[s_bounds] == "#" for s in seek if map.is_in_bounds(s_bounds := pos + s)]
            if len(corners) == 3 and all(corners):
                squares += 1
    return squares


def rotate(vector: Position):
    #   1->2     2->3     3->4      4->1
    # [(3, 1), (-1, 3), (-3, -1), ( 1, -3)]
    #  (a, b)->(-b, a)
    #          ( c, d)->(-d,  c)
    #                   ( e,  f)->(-f,  e)
    return Position(-vector.y, vector.x)


def part2():
    # Can be used to solve p1 (same logic, just filter linear vectors)
    squares = 0
    for start_tree in map.find_all("#"):
        for end_tree in map.find_all("#"):
            # every tree two-by-two
            if start_tree == end_tree or end_tree.x <= start_tree.x or end_tree.y < start_tree.y:
                # checking only bottom right corner
                continue

            vec = end_tree - start_tree
            corner1 = end_tree + rotate(vec)
            corner2 = corner1 + rotate(rotate(vec))
            if not (map.is_in_bounds(corner1) and map.is_in_bounds(corner2)):
                continue
            if map[corner1] == map[corner2] == "#":
                squares += 1
    return squares
