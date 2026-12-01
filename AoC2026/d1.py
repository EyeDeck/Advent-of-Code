from collections import Counter
from aoc import *

if __name__ == '__main__':
    setday(1)

    data = [x[0] for x in Counter(parse_lines(func=int)).most_common()]

    print('part1:', math.prod(data[:3]))
    print('part2:', math.prod(data[-3:]))

