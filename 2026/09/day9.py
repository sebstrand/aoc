from aocl import *
import numpy as np
from collections import deque
import sys
sys.setrecursionlimit(1000)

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
        repaired, _ = partial_repair(mainboard)
        print('Starting point:')
        print_board(repaired)
        circuits = find_circuits(repaired)
        return 0

        repaired = repair(mainboard)
        if repaired is None:
            return 0
        print_board(repaired)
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
                for d, d_connect in connect.items():
                    combo = 0
                    if d == 'n': combo += (V + C_NW + C_NE)
                    elif d == 's': combo += (V + C_SW + C_SE)
                    elif d == 'w': combo += (H + C_NW + C_SW)
                    elif d == 'e': combo += (H + C_NE + C_SE)
                    new_traces &= (combo if d_connect else ~combo)

                if new_traces != traces:
                    if new_traces == 0:
                        return None, False
                    else:
                        new_board[y, x] = new_traces
                        progress = True

        if not progress:
            complete = (partial == 0) and is_complete_circuit(new_board)
            return new_board, complete


def repair(mainboard):
    new_board, complete = partial_repair(mainboard)
    if new_board is None:
        return None

    if complete: return new_board

    num_possible_traces = np.bitwise_count(new_board)
    undecided = np.where(num_possible_traces > 1)
    if len(undecided[0]) == 0: return None

    rows, cols = num_possible_traces.shape
    row_possible_traces = sorted(filter(
        lambda v: v[0] > rows,
        zip(num_possible_traces.sum(axis=1), range(rows))
    ))
    col_possible_traces = sorted(filter(
        lambda v: v[0] > cols,
        zip(num_possible_traces.sum(axis=0), range(cols))
    ))
    row, col = None, None
    if row_possible_traces[0][0] <= col_possible_traces[0][0]:
        row = row_possible_traces[0][1]
        for _, col in col_possible_traces:
            if num_possible_traces[row, col] > 1:
                break
    else:
        col = col_possible_traces[0][1]
        for _, row in row_possible_traces:
            if num_possible_traces[row, col] > 1:
                break

    assert row is not None
    assert col is not None
    pos = (row, col)
    if num_possible_traces[pos] <= 1:
        print('unpossible')
        assert False

    # print(list((int(y), int(x)) for y, x in zip(*undecided)))
    # pos = undecided[0][0], undecided[1][0]
    pos_traces = mainboard[pos]
    # print('picked', pos, pos_traces)
    print_board(new_board, pos)
    print()

    for trace in (V, H, C_NW, C_NE, C_SW, C_SE):
        if pos_traces & trace == 0:
            continue
        new_board[pos] = trace
        repaired = repair(new_board)
        if repaired is not None:
            return repaired
    return None


def is_complete_circuit(mainboard):
    traces = np.where(mainboard != OBSTRUCTION)
    unobstructed = len(traces[0])
    if unobstructed == 0: return False

    first = traces[0][0], traces[0][1]
    seen = follow_circuit(mainboard, first)
    return len(seen) == unobstructed


def follow_circuit(mainboard, start):
    seen = set()
    next_pos = deque((start,))
    while len(next_pos):
        pos = next_pos.popleft()
        seen.add(pos)

        trace = mainboard[pos]
        y, x = pos
        if trace == V:
            a, b = (y - 1, x), (y + 1, x)
        elif trace == H:
            a, b = (y, x - 1), (y, x + 1)
        elif trace == C_NW:
            a, b = (y - 1, x), (y, x - 1)
        elif trace == C_NE:
            a, b = (y - 1, x), (y, x + 1)
        elif trace == C_SW:
            a, b = (y + 1, x), (y, x - 1)
        elif trace == C_SE:
            a, b = (y + 1, x), (y, x + 1)
        else:
            break

        if a not in seen and mainboard[a].bit_count() == 1: next_pos.append(a)
        if b not in seen and mainboard[b].bit_count() == 1: next_pos.append(b)
    return seen


def find_circuits(mainboard):
    traces = np.where(mainboard != OBSTRUCTION)
    circuits = np.zeros_like(mainboard)
    circuits[np.where(mainboard == OBSTRUCTION)] = -1

    circuit_id = 0
    for y, x in zip(*traces):
        if circuits[y, x] != 0: continue
        trace = mainboard[y, x]
        if trace != DAMAGE and trace.bit_count() == 1:
            circuit_id += 1
            for seen in follow_circuit(mainboard, (y, x)):
                circuits[seen] = circuit_id
    return circuits


def print_board(mainboard, mark_pos=None):
    inv_tiles = {v: k for k, v in trace_map.items()}
    rows, cols = mainboard.shape
    for y in range(rows):
        for x in range(cols):
            mark = (mark_pos == (y, x))
            trace = inv_tiles.get(mainboard[y, x], '.')
            if mark: trace = term_effect(trace, Terminal.REVERSE, Terminal.B_CYAN)
            print(trace, end='')
        print()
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
    _input_file = 'example2'
    expected = {
        'input': (8151236441, None),  # 8870749437 too high
        'example': (290521, 662985),
        'example2': (1853455, 2663193),
    }[_input_file]

    # run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
