from collections import Counter

from aoc import *


def try_interval(line, interval, max_len):
    for idx1, char1 in enumerate(line):
        if char1 == '?':
            continue

        for idx2 in range(idx1, max_len, interval):
            char2 = line[idx2]
            if char2 != '?' and char1 != char2:
                return False
    return True


def find_len(line):
    max_len = len(line)

    chars = Counter(line)
    if len(chars) == 1 or (len(chars) == 2 and '?' in line):
        return 1

    for interval in range(1, max_len):
        if try_interval(line, interval, max_len):
            return interval

    return max_len


if __name__ == '__main__':
    setday(4)

    print('part1:', sum(find_len(line) for line in parse_lines()))
    print('part2:', find_len(''.join(parse_lines())))
