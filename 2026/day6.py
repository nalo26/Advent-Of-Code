import math
from collections import deque

import networkx as nx

from lib.input import get_input
from lib.map import Map, Position

lines = get_input(2026, 6).splitlines()

POS1 = Position(47, 30)
POS2 = Position(29, 59)
POS3 = Position(56, 35)
VEC1 = POS2 - POS1
VEC2 = POS3 - POS2

g = nx.Graph()
for line in lines:
    a, b = line.split("-")
    b = b.split(",")
    for neigh in b:
        g.add_edge(int(a), int(neigh))


def part1():
    return nx.center(g)[0]


def grid_graph_to_map(graph: nx.Graph) -> Map:
    s = math.isqrt(len(graph))
    h = s // 2

    center = part1()
    neighs = list(graph[center])
    # split the 4 neighbours into two opposite pairs
    n1 = neighs[0]
    (o1,) = [w for w in neighs[1:] if not set(graph[w]) & set(graph[n1]) - {center}]
    n2, o2 = [w for w in neighs if w not in (n1, o1)]

    def bfs(srcs):
        d = {v: 0 for v in srcs}
        q = deque(d)
        while q:
            u = q.popleft()
            for w in graph[u]:
                if w not in d:
                    d[w] = d[u] + 1
                    q.append(w)
        return d

    dA, dAw = bfs([n1]), bfs([o1])  # pair 1 -> column axis
    dB, dBw = bfs([n2]), bfs([o2])  # pair 2 -> row axis

    col_axis = [v for v in graph if dA[v] == dAw[v]]  # vertical line through center
    row_axis = [v for v in graph if dB[v] == dBw[v]]  # horizontal line through center

    dCol = bfs(col_axis)  # |col - h| for every node
    dRow = bfs(row_axis)  # |row - h|

    map = Map([[None] * s for _ in range(s)])
    for v in graph:
        col = h + (1 if dA[v] < dAw[v] else -1) * dCol[v]
        row = h + (1 if dB[v] < dBw[v] else -1) * dRow[v]
        map[(row, col)] = v

    return map


def part2():
    map = grid_graph_to_map(g)
    for _ in range(4):
        # rotate grid until points (vectors) are aligned
        vec1 = map.find(2) - map.find(1)
        vec2 = map.find(3) - map.find(2)

        if (vec1, vec2) == (VEC1, VEC2):
            diff = POS1 - map.find(1)
            coord = map.find(2026) + diff
            return f"{coord.x},{coord.y}"

        map = map.rotate()

    return "Not found :("
