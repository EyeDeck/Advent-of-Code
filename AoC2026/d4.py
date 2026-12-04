import itertools
from collections import Counter

from aoc import *

def test_broot(line, chars):
    for subln in range(2, len(line)):
        for substr in itertools.product(chars, repeat=subln):
            for i, c in enumerate(line):
                if c != '?' and c != substr[i % subln]:
                    break
            else:
                return subln

    return len(line)


def p1():
    data = parse_lines()

    acc = 0
    for line in data:
        chars = Counter(line)
        if len(chars) == 1 or (len(chars) <= 2 and '?' in line):
            acc += 1
            continue

        if '?' in chars:
            del chars['?']

        acc += test_broot(line, chars.keys())

    return acc


def p2():
    data = parse_lines()
    line = ''.join(data)

    maxln = len(line)

    for interval in range(1, maxln):
        for l_i, l_c in enumerate(line):
            bad = False
            if l_c == '?':
                continue

            for idx in range(l_i, maxln, interval):
                c = line[idx]
                if c != '?' and c != l_c:
                    bad = True
                    break
            if bad:
                break
        else:
            return interval

    return die()


if __name__ == '__main__':
    setday(4)

    print('part1:', p1())
    print('part2:', p2())
