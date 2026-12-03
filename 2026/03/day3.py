from aocl import *


def solve(input_file, p1=True):
    lines = read_lines(input_file, skip_empty=False)
    lines.append('')

    maps = []
    last_empty = -1
    for n, line in enumerate(lines):
        if line: continue
        maps.append(lines[last_empty + 1:n])
        last_empty = n

    return tuple(count_squares(map, not p1) for map in maps)


def count_squares(m, rot=False):
    count = 0
    map_size = len(m)
    for y in range(map_size):
        for x in range(map_size):
            count += count_squares_from(m, x, y, rot)
    return count


def count_squares_from(m, x, y, rot):
    if m[y][x] != '#':
        return 0

    count = 0
    map_size = len(m)
    for size in range(1, map_size):
        max_tilt = size - 1 if rot else 0
        for tilt in range(max_tilt + 1):
            adj_x = x - tilt
            if adj_x < 0 or adj_x + size >= map_size: continue
            if y + max(size, tilt) >= map_size: continue
            if m[y + tilt][adj_x + size] != '#': continue
            if m[y + size][adj_x + size - tilt] != '#': continue
            if m[y + size - tilt][adj_x] != '#': continue
            count += 1
    return count


def main():
    _input_file = 'input'
    expected = {
        'input': ((334,), (1620,)),
        'example': ((1, 1, 1, 1, 2, 2, 2, 2, 5, 30), None),
        'example2': (None, (1, 1, 1, 1, 6, 6, 5, 196)),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
