from collections import Counter

from aoc import *


def p1():
    acc = 0
    data = parse_lines()[0]
    colors = 'roygbv'
    c_i = {k:v for v,k in enumerate(colors)}

    for char in data:
        mpos = acc % 6

        idx = c_i[char]

        off = idx - mpos

        if off <= 0:
            off += 6

        # print(f'char {char} at {acc}, idx {idx}, off {off}, acc {acc}')
        acc += off

    return acc


def p2():
    data = Counter(parse_lines()[0])
    print(data)

    colors = 'roygbv'
    c_i = {k:v for v,k in enumerate(colors)}

    acc = 0
    curr = 'r'
    while data:
        best = 0
        best_c = ''

        for char, ct in data.items():
            off = c_i[char] - c_i[curr]
            if off <= 0:
                off += 6
            # print('dist from', curr, c_i[curr], 'to', char, c_i[char], '=', off)
            if off > best:
                best = off
                best_c = char

        # print(best, best_c)

        acc += best
        acc += 6 * (data[best_c]-1)

        curr = best_c

        del data[best_c]

    return acc


if __name__ == '__main__':
    setday(2)

    print('part1:', p1())
    print('part2:', p2())
