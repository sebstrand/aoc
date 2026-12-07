from aocl import *
from collections import namedtuple
import numpy as np
import itertools


Location = namedtuple('Point', ['loc_id', 'src_id', 'multiplier', 'vector'])


def solve(input_file, p1=True):
    instruction_text = read_lines(input_file)
    target_id = 'SHOVEL' if p1 else 'X'

    instructions_by_id = init_instructions(instruction_text)
    discard_unused(target_id, instructions_by_id)

    return solve_equations(instructions_by_id)[target_id]


def init_instructions(instruction_text):
    instructions_by_id = {}

    def add_location(location):
        lst = instructions_by_id.setdefault(location.loc_id, [])
        lst.append(location)

    # Extract each instruction as either a complex position or n Location(s).
    for instruction in instruction_text:
        parts = splits(instruction)
        if 'is at' in instruction:
            # Text: A is at x,y
            pos = complex(*ints(parts[-1]))
            a = parts[0]
            # A = 1*(x,y)
            add_location(Location(a, None, 1, pos))
        elif 'is between' in instruction:
            # Text: A is between B and C
            #   B--(v)-->A--(v)-->C
            #   |------(2*v)----->|
            a, b, c = parts[0], parts[-3], parts[-1]
            # A = B + 0.5*(B->C)
            add_location(Location(a, b, +0.5, (b, c)))
            # B = A - 1*(A->C)
            add_location(Location(b, a, -1, (a, c)))
            # C = A + 1*(B->A)
            add_location(Location(c, a, +1, (b, a)))
        else:
            # Text: A is x,y from B
            #   B--(x,y)-->A
            # v = (x,y)
            v = complex(*ints(parts[2]))
            a, b = parts[0], parts[-1]
            #  A = B + v
            add_location(Location(a, b, +1, v))
            #  B = A - v
            add_location(Location(b, a, -1, v))

    return instructions_by_id


def discard_unused(target_id, instructions_by_id):
    """Finds all locations seen when starting from target, then discards instructions for unseen locations"""
    seen = set()
    queue = [target_id]

    while len(queue):
        loc_id = queue.pop(0)
        if loc_id in seen: continue
        seen.add(loc_id)

        for loc in instructions_by_id.get(loc_id):
            queue.append(loc.loc_id)
            if loc.src_id:
                queue.append(loc.src_id)
            if not is_coord(loc.vector):
                queue += list(loc.vector)

    for key in list(instructions_by_id.keys()):
        if key not in seen:
            del instructions_by_id[key]


def solve_equations(instructions_by_id):
    m = sum(map(lambda p: len(p), instructions_by_id.values()))
    n = len(instructions_by_id)
    a = np.zeros((m, n))
    b = np.zeros((m,), dtype=np.complex128)
    id_to_col = dict(zip(instructions_by_id.keys(), range(n)))

    for row, loc in enumerate(itertools.chain.from_iterable(instructions_by_id.values())):
        col_a = id_to_col[loc.loc_id]

        if is_coord(loc.vector):
            # A = B + n * (x,y)
            # => A - B = n * (x,y)
            a[row, col_a] = 1
            if loc.src_id:
                col_b = id_to_col[loc.src_id]
                a[row, col_b] = -1
            b[row] = loc.multiplier * loc.vector
        else:
            col_b = id_to_col[loc.vector[0]]
            col_c = id_to_col[loc.vector[1]]

            if loc.src_id == loc.vector[0]:
                # A = B + n * (B->C)
                # => A = B + n * (C-B)
                # => -A + (1-n)B + nC = 0
                a[row, col_b] = 1 - loc.multiplier
                a[row, col_c] = loc.multiplier
            elif loc.src_id == loc.vector[1]:
                # A = C + n * (B->C)
                # => A = C + n * (C-B)
                # => -A + (1+n)C - nB = 0
                a[row, col_b] = -loc.multiplier
                a[row, col_c] = 1 + loc.multiplier

            a[row, col_a] = -1
            b[row] = 0

    x, _, _, _ = np.linalg.lstsq(a, b)
    result = {}
    col_to_id = list(id_to_col.keys())
    for r, pos in enumerate(x):
        result[col_to_id[r]] = (round(pos.real), round(pos.imag))
    return result


def is_coord(pos):
    return isinstance(pos, complex)


def main():
    _input_file = 'input'
    expected = {
        'input': ((19621, 15815), (18190, 16368)),
        'example': ((10185, 13797), None),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
