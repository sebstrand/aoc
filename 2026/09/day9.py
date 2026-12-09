from aocl import *
import numpy as np

DAMAGE = 0
V = 1
H = 2
OBSTRUCTION = 3
C_SE = 4
C_SW = 5
C_NE = 6
C_NW = 7

traces = {
    '.': DAMAGE,
    '|': V,
    '-': H,
    '#': OBSTRUCTION,
    'F': C_SE,
    '7': C_SW,
    'L': C_NE,
    'J': C_NW,
}

times = {
    V: 2,
    H: 3,
    C_SE: 5,
    C_SW: 7,
    C_NE: 11,
    C_NW: 13,
}


def solve(input_file, p1=True):
    lines = read_lines(input_file)

    mainboard = gridify(lines, lambda t: traces[t])

    if p1:
        valid, _ = partial_repair(mainboard)
        assert valid
    else:
        #   F-7#F7
        #   L.....
        #   F..JF.
        #   L..7..
        #   F.....
        #   L-J#LJ

        damage = {(int(p[0]), int(p[1])): set() for p in np.where(mainboard == DAMAGE)}
        while True:
            repaired = False
            for pos in np.where(mainboard == DAMAGE):
                n = neighbors_2d(mainboard, pos, named=True, valid_only=True)
                valid, repaired = partial_repair(mainboard)
            if repaired: break
            break
    print_board(mainboard)

    return print_time(mainboard)


def partial_repair(mainboard):
    rows, cols = mainboard.shape
    while True:
        added = 0
        for y in range(rows):
            for x in range(cols):
                if mainboard[y][x] != DAMAGE: continue

                n = neighbors_2d(mainboard, (y, x), named=True, valid_only=True)
                trace = None
                open_dirs = set()
                must_dirs = set()
                for d, (_, n_trace) in n.items():
                    if n_trace == OBSTRUCTION: continue
                    if n_trace == DAMAGE:
                        open_dirs.add(d)
                    elif n_trace == V and d in ('n', 's'):
                        must_dirs.add(d)
                    elif n_trace == H and d in ('w', 'e'):
                        must_dirs.add(d)
                    elif n_trace == C_NE and d in ('s', 'w'):
                        must_dirs.add(d)
                    elif n_trace == C_NW and d in ('s', 'e'):
                        must_dirs.add(d)
                    elif n_trace == C_SE and d in ('n', 'w'):
                        must_dirs.add(d)
                    elif n_trace == C_SW and d in ('n', 'e'):
                        must_dirs.add(d)

                if len(must_dirs) > 2:
                    return False, False

                if len(must_dirs) == 2:
                    dirs = must_dirs
                elif len(must_dirs) + len(open_dirs) == 2:
                    dirs = must_dirs.union(open_dirs)
                else:
                    dirs = set()

                if len(dirs) == 2:
                    if dirs == {'n', 'w'}: trace = C_NW
                    elif dirs == {'n', 'e'}: trace = C_NE
                    elif dirs == {'s', 'w'}: trace = C_SW
                    elif dirs == {'s', 'e'}: trace = C_SE
                    elif dirs == {'n', 's'}: trace = V
                    elif dirs == {'w', 'e'}: trace = H
                if trace:
                    mainboard[y, x] = trace
                    added += 1
        if added == 0:
            break
    return True, len(np.where(mainboard == DAMAGE)[0]) == 0


def print_board(mainboard):
    inv_tiles = {v: k for k, v in traces.items()}
    rows, cols = mainboard.shape
    for y in range(rows):
        for x in range(cols):
            print(inv_tiles[mainboard[y, x]], end='')
        print()


def print_time(mainboard):
    rows, cols = mainboard.shape
    time = 0
    for y in range(rows):
        for x in range(cols):
            pos_factor = 1 + y + 1000 * x
            time += pos_factor * times.get(mainboard[y, x], 0)
    return time


def main():
    _input_file = 'example'
    expected = {
        'input': (8151236441, None),
        'example': (290521, 662985),
        'example2': (1853455, 2663193),
    }[_input_file]

    #run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
