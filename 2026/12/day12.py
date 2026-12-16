from aocl import *
import functools
import numpy as np


def solve(input_file, expansion=0):
    rooms = read_rooms(read_lines(input_file))
    # print('Rooms:', rooms)
    for d in 'nswe':
        print('T', d, '\n', rooms['T'][2][d])

    # print(traverse(CacheIgnore(rooms), 'T', 'l', 'r', 0))


def read_rooms(lines):
    rooms = {}
    room = ([], [], {})
    for line in lines:
        if line.startswith('Room'):
            room_id = line[-3]
            rooms[room_id] = room
        else:
            room[1 if '#' in line else 0].append(line)

    for room in rooms.values():
        room_mun, cost = room[1:3]
        rows, cols = len(room_mun), len(room_mun[0])

        for d in 'nswe':
            cost[d] = np.zeros((rows, cols), dtype=np.int8) - 1
        opp_dir = {'n': 's', 's': 'n', 'e': 'w', 'w': 'e'}

        for y in range(rows):
            for x in range(cols):
                c = -1 if room_mun[y][x] == '#' else 1
                neighbors = neighbors_2d(room_mun, (y, x), valid_only=True, named=True)
                for d in 'nswe':
                    n = neighbors.get(opp_dir[d])
                    cost[d][y, x] = c if n is not None and n[1] == '.' else -1
    return rooms


@functools.cache
def traverse(rooms, room_id, src_dir, dst_dir, recursion_depth):
    room_rec, room_mun = rooms[room_id]
    if recursion_depth == 0:
        pass
    else:
        pass


def main():
    _input_file = 'example'
    expected = {
        'input': (None, None),
        'example': (19472200, None),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], expansion=8)
    # run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
