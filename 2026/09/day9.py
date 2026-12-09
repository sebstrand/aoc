from aocl import *
import numpy as np

# DAMAGE = '.'
# V = '|'
# H = '-'
# OBSTRUCTION = '#'
# C_SE = 'F'
# C_SW = '7'
# C_NE = 'L'
# C_NW = 'J'
OBSTRUCTION = 1
DAMAGE = 2
V = 4
H = 8
C_SE = 16
C_SW = 32
C_NE = 64
C_NW = 128

trace_map = {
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

    mainboard = gridify(lines, lambda t: trace_map[t])
    print_board(mainboard)

    mainboard[mainboard == DAMAGE] = V + H + C_NW + C_NE + C_SW + C_SE
    if p1:
        repaired, _ = partial_repair(mainboard)
    else:
        repaired = repair(mainboard)
        if repaired is None:
            return 0
    return print_time(repaired)


def partial_repair(mainboard):
    rows, cols = mainboard.shape
    new_board = np.copy(mainboard)

    while True:
        partial = rows * cols
        progress = False

        for y in range(rows):
            for x in range(cols):
                traces = new_board[y, x]
                old_len = traces.bit_count()
                if old_len == 1:
                    partial -= 1
                    continue
                elif old_len == 0:
                    return None, False

                n = neighbors_2d(new_board, (y, x), named=True, valid_only=False)
                connect = {}
                for d, neighbor in n.items():
                    n_traces = 0 if neighbor is None else neighbor[1]
                    if neighbor is None or n_traces == OBSTRUCTION:
                        connect[d] = False
                    elif d == 'n':
                        if n_traces & (V + C_SW + C_SE) == 0:
                            connect[d] = False
                        elif n_traces & (H + C_NW + C_NE) == 0:
                            connect[d] = True
                    elif d == 's':
                        if n_traces & (V + C_NW + C_NE) == 0:
                            connect[d] = False
                        elif n_traces & (H + C_SW + C_SE) == 0:
                            connect[d] = True
                    elif d == 'w':
                        if n_traces & (H + C_NE + C_SE) == 0:
                            connect[d] = False
                        elif n_traces & (V + C_NW + C_SW) == 0:
                            connect[d] = True
                    elif d == 'e':
                        if n_traces & (H + C_NW + C_SW) == 0:
                            connect[d] = False
                        elif n_traces & (V + C_NE + C_SE) == 0:
                            connect[d] = True

                if len(connect) == 0:
                    continue

                new_traces = traces
                for d in 'nswe':
                    d_connect = connect.get(d, None)
                    if d_connect is None: continue
                    if d_connect:
                        # method_name = 'intersection' if d_connect else 'difference'
                        if d == 'n': new_traces &= (V + C_NW + C_NE)
                        if d == 's': new_traces &= (V + C_SW + C_SE)
                        if d == 'w': new_traces &= (H + C_NW + C_SW)
                        if d == 'e': new_traces &= (H + C_NE + C_SE)
                    else:
                        if d == 'n': new_traces &= ~(V + C_NW + C_NE)
                        if d == 's': new_traces &= ~(V + C_SW + C_SE)
                        if d == 'w': new_traces &= ~(H + C_NW + C_SW)
                        if d == 'e': new_traces &= ~(H + C_NE + C_SE)

                if new_traces != traces:
                    if new_traces == 0:
                        return None, False
                    else:
                        new_board[y, x] = new_traces
                        progress = True

        if not progress:
            return new_board, partial == 0


def repair(mainboard):
    new_board, complete = partial_repair(mainboard)
    if not new_board:
        print('==== NOPE ====')
        return None

    print_board(new_board)
    print()
    if complete: return new_board

    undecided = sorted((len(item[1]), item) for item in new_board.items() if len(item[1]) > 1)
    print(undecided)
    pos, pos_traces = undecided[0][1]
    print('picked', pos)

    if len(pos_traces) == 1:
        return new_board

    for trace in pos_traces:
        new_board[pos] = {trace}
        print('try', pos, trace, 'out of', pos_traces)
        repaired = repair(new_board)
        if repaired:
            print('yes', pos, trace)
            return repaired
    return None


def print_board(mainboard):
    inv_tiles = {v: k for k, v in trace_map.items()}
    rows, cols = mainboard.shape
    for y in range(rows):
        for x in range(cols):
            trace = inv_tiles.get(mainboard[y, x], '.')
            print(trace, end='')
        print()


def print_time(mainboard):
    rows, cols = mainboard.shape
    time = 0
    for y in range(rows):
        for x in range(cols):
            pos_factor = 1 + y + 1000 * x
            trace = mainboard[y, x]
            time += pos_factor * times.get(trace, 0)
    return time


def main():
    _input_file = 'input'
    expected = {
        'input': (8151236441, None),  # 8870749437 too high
        'example': (290521, 662985),
        'example2': (1853455, 2663193),
    }[_input_file]

    # run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
