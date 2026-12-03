from aoc import *


def p1():
    acc = 0
    grid, inverse, unique = parse_grid()

    trees = inverse['#']

    mx = max(grid_bounds(trees))

    print(trees, mx)

    for a in trees:
        for size in range(1,mx+1):
            b, c, d = vadd(a, (size, 0)), vadd(a, (size, size)), vadd(a, (0, size))
            if b in trees and c in trees and d in trees:
                acc += 1

    return acc


def p2():
    acc = 0
    grid, inverse, unique = parse_grid()

    trees = set(inverse['#'])

    mx = max(grid_bounds(trees))

    # print(trees, mx)
    print(len(trees))

    seen = set()
    for a in trees:
        for b in trees:
            if a == b:
                continue
            diff = vsub(b, a)
            # diff2 = vsub(b,a)

            c = vadd(a, (-diff[1], diff[0]))
            d = vadd(b, (-diff[1], diff[0]))

            frz = frozenset({a,b,c,d})

            if not frz <= trees:
                continue

            if frz in seen:
                continue

            # print_2d('.', {a:'a', b:'b', c:'c', d: 'd'})
            # print(a, b, diff, ';', c, d)

            acc += 1
            seen.add(frz)
            # input()


    return acc


if __name__ == '__main__':
    setday(3)

    print('part1:', p1())
    print('part2:', p2())
