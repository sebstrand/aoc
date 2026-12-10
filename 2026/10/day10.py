from functools import reduce
import numpy as np
import operator
from aocl import *


PATH = 0
ROBOT = 1
SHELTER = 2
CRYSTAL = 9

tile_map = {
    '.': PATH,
    '@': ROBOT,
    'S': SHELTER,
    '#': CRYSTAL,
}

def solve(input_file, p1=True):
    lines = read_lines(input_file, skip_empty=False)
    lines.append('')

    regions = []
    pos = 0
    while True:
        try:
            end = lines.index('', pos)
        except ValueError:
            break
        region = gridify(lines[pos:end], tile_map.get)
        regions.append(region)
        pos = end + 1

    move_costs = []
    for region in regions:
        move_costs.append(build_costs(region))

    min_instructions = []
    for n, region in enumerate(regions):
        robots = list(zip(*np.where(region == ROBOT)))
        shelters = list(zip(*np.where(region == SHELTER)))
        occupied = set()
        region_sum = 0
        for robot in robots:
            dist_to_shelters = []
            for s, shelter in enumerate(shelters):
                if s in occupied: continue
                distances, prev = dijkstra_grid(move_costs[n], robot, shelter)
                if distances[shelter] < np.inf:
                    dist_to_shelters.append((int(distances[shelter]), s))
            dist_to_safety, ns = min(dist_to_shelters)
            region_sum += dist_to_safety
            occupied.add(ns)
        min_instructions.append(region_sum)

    return reduce(operator.mul, min_instructions)


def build_costs(region):
    rows, cols = region.shape
    costs = {d: np.zeros((rows, cols)) + np.inf for d in 'nswe'}
    for y in range(rows):
        for x in range(cols):
            tile = region[y, x]
            if tile == PATH or tile == SHELTER or tile == ROBOT:
                for n, (n_pos, n_tile) in neighbors_2d(region, (y, x), named=True, valid_only=True).items():
                    if n_tile == PATH or n_tile == SHELTER or n_tile == ROBOT:
                        move_dir = {'n': 's', 's': 'n', 'e': 'w', 'w': 'e'}[n]
                        costs[move_dir][y, x] = 1
    return costs


def main():
    _input_file = 'input'
    expected = {
        'input': (45164500992, None),
        'example': (48384, None),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    # run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
