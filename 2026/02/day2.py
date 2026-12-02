from aocl import *

pattern = 'roygbv'
pattern_double = 2 * pattern


def solve(input_file, p1=True):
    programs = read_lines(input_file)

    distances = []
    for program in programs:
        if p1:
            distances.append(follow_program(program))
        else:
            distances.append(max_dist_for_program(program))
    return tuple(distances)


def follow_program(program):
    distance = 0
    pattern_pos = pattern.index('r')
    for c in program:
        move = move_distance(c, pattern_pos)
        distance += move
        pattern_pos = (pattern_pos + move) % len(pattern)

    return distance


def max_dist_for_program(program):
    distance = 0
    pattern_pos = pattern.index('r')
    program = list(program)
    while len(program):
        max_move = 0
        for c in program:
            move = move_distance(c, pattern_pos)
            if move > max_move:
                max_move = move
        distance += max_move
        pattern_pos = (pattern_pos + max_move) % len(pattern)
        program.remove(pattern[pattern_pos])

    return distance


def move_distance(c, pos):
    return pattern_double.index(c, pos + 1) - pos


def main():
    _input_file = 'input'
    expected = {
        'input': ((3568,), (5845,)),
        'example': ((16, 11, 30, 35), None),
        'example2': (None, (32, 33, 55, 103)),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
