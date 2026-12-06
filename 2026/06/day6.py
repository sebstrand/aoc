from aocl import *
import math
import numpy as np
import itertools


def solve(input_file, fix_points=None, fix_target=None):
    connections = list(ints(line, (r'[,-]',)) for line in read_lines(input_file))
    gd = init_grid_data(connections)

    dist, _ = dijkstra(gd.adjacency, gd.first_corner)
    gd.dist_first_corner = dist

    grid = seed_grid(gd)
    resolved_grid = resolve_grid(gd, grid)

    p1 = 1 + int(resolved_grid[gd.edge_to_center, gd.edge_to_center])

    # Rotate and flip until the adjusted coordinates line up
    target_1, target_2, target_3 = fix_points
    p2 = None
    for rot in range(4):
        rot_grid = np.rot90(resolved_grid, rot)
        for test_grid in rot_grid, np.flipud(rot_grid):
            pos_1 = find_light_pos(test_grid, 0)
            pos_2 = find_light_pos(test_grid, 1)
            pos_3 = find_light_pos(test_grid, 2)

            adj_1 = (target_1[0] - pos_1[0], target_1[1] - pos_1[1])
            adj_2 = (target_2[0] - pos_2[0], target_2[1] - pos_2[1])
            adj_3 = (target_3[0] - pos_3[0], target_3[1] - pos_3[1])

            if adj_1 == adj_2 == adj_3:
                pos = find_light_pos(test_grid, fix_target - 1)
                p2 = pos[0] + adj_1[0], pos[1] + adj_1[1]
    return p1, p2


def find_light_pos(grid, light):
    rows, cols = np.where(grid == light)
    return int(rows[0]), int(cols[0])


def init_grid_data(connections):
    gd = GridData()
    gd.num_lights = max(itertools.chain.from_iterable(connections))

    # Make adjacency matrix
    gd.adjacency = np.zeros((gd.num_lights, gd.num_lights))
    for connection in connections:
        light_id = connection[0]
        for other in connection[1:]:
            gd.adjacency[light_id - 1][other - 1] = 1
            gd.adjacency[other - 1][light_id - 1] = 1

    unconnected = 0
    gd.first_corner = None
    for n in range(gd.num_lights):
        cons = np.nonzero(gd.adjacency[n])[0].size
        if cons == 0:
            unconnected += 1
        elif cons == 2 and not gd.first_corner:
            gd.first_corner = n

    gd.num_connected_lights = gd.num_lights - unconnected
    gd.edge_length = int(math.sqrt(gd.num_connected_lights))
    gd.edge_to_center = gd.edge_length // 2
    return gd


def seed_grid(gd):
    grid = []
    for y in range(gd.edge_length):
        grid.append(list(set(range(gd.num_lights)) for _ in range(gd.edge_length)))

    # Fix first corner and its neighbors
    grid[0][0].intersection_update({gd.first_corner})

    c1, c2 = np.where(gd.dist_first_corner == 1)[0]
    grid[0][1].intersection_update({int(c1)})
    grid[1][0].intersection_update({int(c2)})

    return grid


def resolve_grid(gd, grid):
    already_fixed = set()

    while len(already_fixed) < gd.num_connected_lights:
        for y, row in enumerate(grid):
            for x, candidates in enumerate(row):
                if len(candidates) > 1:
                    discarded = set(already_fixed)
                    neighbors = neighbors_2d(grid, (y, x), valid_only=True)
                    fixed_neighbors = list(next(iter(n)) for _, n in neighbors if len(n) == 1)
                    for candidate in candidates:
                        if len(fixed_neighbors) > 0 and \
                                not all(gd.adjacency[fn][candidate] > 0 for fn in fixed_neighbors):
                            # Eliminate candidate which is not a neighbor of all fixed neighbors
                            discarded.add(candidate)
                        else:
                            # Eliminate candidates with the wrong distance to the first corner
                            actual_dist = manhattan((y, x), (0, 0))
                            candidate_dist = gd.dist_first_corner[candidate]
                            if actual_dist != candidate_dist:
                                discarded.add(candidate)

                    candidates.difference_update(discarded)

                if len(candidates) == 1:
                    already_fixed.add(next(iter(candidates)))

    resolved_grid = np.zeros((gd.edge_length, gd.edge_length))
    for y, row in enumerate(grid):
        for x, candidates in enumerate(row):
            resolved_grid[y, x] = next(iter(candidates))
    return resolved_grid


class GridData:
    def __repr__(self):
        return str(self.__dict__)


def main():
    _input_file = 'input'
    expected = {
        'input': (1079, (31, 40)),
        'example': (6, (12, 22)),
    }[_input_file]

    fix_points = {
        'input': ((47, 30), (29, 59), (56, 35)),
        'example': ((11, 20), (10, 22), (12, 20)),
    }[_input_file]

    fix_target = {'input': 2026, 'example': 7}[_input_file]

    run(__file__, solve, _input_file, expected, fix_points=fix_points, fix_target=fix_target)


if __name__ == '__main__':
    main()
