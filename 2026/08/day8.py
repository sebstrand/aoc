from aocl import *


def solve(input_file, start_adjust=0):
    seed, pw_start, pw_length = list(labeline(line, False) for line in read_lines(input_file))

    pw_start = int(pw_start.content) + start_adjust - 1
    pw_length = int(pw_length.content)

    pw = ''
    for pw_char in range(pw_start, pw_start + pw_length):
        pw += find_pw_char(seed.content, pw_char)
    return pw


def find_pw_char(seed, q):
    # Seed: abc
    # 0: abc
    # 1: [a]bc(a)
    # 2: a[bc]a(cb)
    # 3: ab[cac]b(cac)
    # 4: abc[acbc]ac(cbca)
    #
    # n=1 => c[ 3: 3+1] = r[0:0+1]
    # n=2 => c[ 4: 4+2] = r[1:1+2]
    # n=3 => c[ 6: 6+3] = r[2:2+3]
    # n=4 => c[ 9: 9+4] = r[3:3+4]
    # n=5 => c[13:13+5] = r[3:3+4]
    #
    # Triangular numbers formula: sum from 1..n = (n(n+1))/2
    #   chunk_start = seed_len + sum(0..(n-1))
    #   qx = q - seed_len
    #   (n(n+1))/2 = qx
    #   n(n+1)=2qx
    #   n^2 + n - 2qx = 0
    #   n = (-1 +- sqrt(1^2 - 4*1*-2qx))/2
    #   => n = (-1 + sqrt(1 + 8qx))/2 (only positive n)

    # Walk q backwards until it reaches a position in the original seed by finding generated chunk
    # that contains q, then mapping q to an index in the (reversed) source chunk.
    while q >= len(seed):
        qx = q - len(seed)
        n = int((-1 + (1 + 8 * qx)**.5) / 2) + 1
        chunk_start = len(seed) + (n - 1) * n // 2
        offset = q - chunk_start
        rev_end = n - 1 + n
        q = rev_end - offset - 1
    return seed[q]


def main():
    _input_file = 'input'
    expected = {
        'input': ('pbbkcsppkvwspbtv', 'kpsctvwsckbtvwps'),
        'example': ('dceacbed', 'edebcaac'),
    }[_input_file]

    run(__file__, solve, _input_file, expected[0], start_adjust=0)
    run(__file__, solve, _input_file, expected[1], start_adjust=100000000000000)


if __name__ == '__main__':
    main()
