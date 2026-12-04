from aocl import *


def solve(input_file, p1=True):
    barcodes = read_lines(input_file)
    if not p1:
        barcodes = [''.join(barcodes)]
    return sum(find_min_instructions(barcode) for barcode in barcodes)


def find_min_instructions(barcode):
    for n in range(1, len(barcode)):
        pattern = barcode[:n]
        if stamp(pattern, barcode):
            return n
    return len(barcode)


def stamp(pattern, barcode):
    pattern = list(pattern)
    for i in range(0, len(barcode), len(pattern)):
        barcode_part = barcode[i:i + len(pattern)]
        if not match(barcode_part, pattern):
            return False
    return True


def match(barcode, pattern):
    for i, c in enumerate(pattern):
        if i >= len(barcode): break
        if barcode[i] != '?':
            if pattern[i] == '?':
                pattern[i] = barcode[i]
            else:
                if c != barcode[i]:
                    return False
    return True


def main():
    _input_file = 'input'
    expected = {
        'input': (8057, 1921),
        'example': (16, None),
        'example2': (None, 16),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], p1=True)
    run(__file__, solve, _input_file, expected[1], p1=False)


if __name__ == '__main__':
    main()
