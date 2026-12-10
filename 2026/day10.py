from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder

from lib.input import get_input
from lib.map import Map

lines = get_input(2026, 10)
# lines = get_input(True, 10)


def part1():
    total_path = 1
    finder = AStarFinder()

    for region in lines.split("\n\n"):
        region_path = 0
        region = Map(region)
        matrix = [[int(cell != "#") for cell in row] for row in region.grid]
        grid = Grid(matrix=matrix)

        for robot in region.find_all("@"):
            start = grid.node(robot.x, robot.y)
            for shelter in region.find_all("S"):
                end = grid.node(shelter.x, shelter.y)
                path, _ = finder.find_path(start, end, grid)

                if path:
                    region_path += len(path) - 1
                    break

        total_path *= region_path
    return total_path


def part2():
    pass  # ahah lol no AGAIN bro what are those part2 this year.
