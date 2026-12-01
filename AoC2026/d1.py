from collections import Counter
from aoc import *

if __name__ == '__main__':
    setday(1)

    print('part1:', math.prod(x[0] for x in Counter(parse_lines(func=int)).most_common(3)))
    print('part2:', math.prod(x[0] for x in Counter(parse_lines(func=int)).most_common()[:-4:-1]))
