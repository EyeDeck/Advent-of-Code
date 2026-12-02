from collections import Counter

from aoc import *


def p1():
    data = parse_lines()[0]

    acc = 0
    for char in data:
        acc += (COLOR_MAP[char] - acc) % 6 or 6

    return acc


def p2():
    data = Counter(parse_lines()[0])

    acc = 0
    char = 'r'
    while data:
        n, char = max(((COLOR_MAP[c] - COLOR_MAP[char]) % 6 or 6, c) for c in data)
        acc += 6 * (data[char]-1) + n

        del data[char]

    return acc


if __name__ == '__main__':
    setday(2)

    COLOR_MAP = {k:v for v,k in enumerate('roygbv')}

    print('part1:', p1())
    print('part2:', p2())
