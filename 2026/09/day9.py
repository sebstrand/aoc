from aocl import *
import numpy as np

DAMAGE = '.'
V = '|'
H = '-'
OBSTRUCTION = '#'
C_SE = 'F'
C_SW = '7'
C_NE = 'L'
C_NW = 'J'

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

    mainboard = {}
    rows = len(lines)
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            mainboard[y, x] = {V, H, C_NW, C_NE, C_SW, C_SE} if char == '.' else {traces[char]}

    # mainboard = gridify(lines, lambda t: traces[t])
    if p1:
        valid, _ = partial_repair(mainboard, rows)
        assert valid
    else:
        damage = {(int(p[0]), int(p[1])): set() for p in np.where(mainboard == DAMAGE)}
        while True:
            repaired = False
            for pos in np.where(mainboard == DAMAGE):
                n = neighbors_2d(mainboard, pos, named=True, valid_only=True)
                valid, repaired = partial_repair(mainboard)
            if repaired: break
            break
    # print_board(mainboard, rows)

    return print_time(mainboard, rows)


def partial_repair(mainboard, rows):
    cols = len(mainboard) // rows
    partial = 0
    while True:
        partial = len(mainboard)
        progress = False
        for y in range(rows):
            for x in range(cols):
                pos_traces = mainboard[y, x]
                old_len = len(pos_traces)
                if old_len == 1:
                    partial -= 1
                    continue

                n = neighbors_2d(mainboard, (y, x), named=True, valid_only=False)
                connect = {}
                for d, neighbor in n.items():
                    n_traces = set() if neighbor is None else neighbor[1]
                    if neighbor is None or OBSTRUCTION in n_traces:
                        connect[d] = False
                    elif d == 'n':
                        if {V, C_SW, C_SE}.isdisjoint(n_traces):
                            connect[d] = False
                        elif {H, C_NW, C_NE}.isdisjoint(n_traces):
                            connect[d] = True
                    elif d == 's':
                        if {V, C_NW, C_NE}.isdisjoint(n_traces):
                            connect[d] = False
                        elif {H, C_SW, C_SE}.isdisjoint(n_traces):
                            connect[d] = True
                    elif d == 'w':
                        if {H, C_NE, C_SE}.isdisjoint(n_traces):
                            connect[d] = False
                        elif {V, C_NW, C_SW}.isdisjoint(n_traces):
                            connect[d] = True
                    elif d == 'e':
                        if {H, C_NW, C_SW}.isdisjoint(n_traces):
                            connect[d] = False
                        elif {V, C_NE, C_SE}.isdisjoint(n_traces):
                            connect[d] = True

                for d in 'nswe':
                    d_connect = connect.get(d, None)
                    if d_connect is None: continue
                    method_name = 'intersection' if d_connect else 'difference'
                    method = getattr(pos_traces, method_name + '_update')
                    if d == 'n': method({V, C_NW, C_NE})
                    if d == 's': method({V, C_SW, C_SE})
                    if d == 'w': method({H, C_NW, C_SW})
                    if d == 'e': method({H, C_NE, C_SE})

                if len(pos_traces) == 0:
                    return False, False
                elif len(pos_traces) < old_len:
                    mainboard[y, x] = pos_traces
                    progress = True
                    if len(pos_traces) == 1:
                        partial -= 1
        if not progress or partial == 0:
            break
    return True, partial == 0


def print_board(mainboard, rows):
    inv_tiles = {v: k for k, v in traces.items()}
    cols = len(mainboard) // rows
    for y in range(rows):
        for x in range(cols):
            trace = mainboard[y, x]
            print(inv_tiles[next(iter(trace))] if len(trace) == 1 else '.', end='')
        print()


def print_time(mainboard, rows):
    cols = len(mainboard) // rows
    time = 0
    for y in range(rows):
        for x in range(cols):
            trace = mainboard[y, x]
            if len(trace) == 1:
                pos_factor = 1 + y + 1000 * x
                time += pos_factor * times.get(next(iter(trace)), 0)
    return time


def main():
    _input_file = 'example'
    expected = {
        'input': (8151236441, None),
        'example': (290521, 662985),
        'example2': (1853455, 2663193),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    # run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
