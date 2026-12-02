from aocl import *
from collections import Counter
import heapq


def solve(input_file, p1=True):
    item_ids = (int(line) for line in read_lines(input_file))

    seen = Counter(item_ids)
    if p1:
        items = heapq.nlargest(3, seen, key=seen.get)
    else:
        items = heapq.nsmallest(3, seen, key=seen.get)

    return items[0] * items[1] * items[2]


def main():
    _input_file = 'input'
    expected = {
        'input': (329571312, 158870400),
        'example': (186276, 193050),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
