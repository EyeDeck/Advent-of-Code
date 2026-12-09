import networkx as nx

from aoc import *


def find_deterministic(grid, inverse):
    unknowns = inverse['.']

    valid_dirs = [
        (( 1,  0), ('7', 'J', '-')),
        (( 0, -1), ('7', 'F', '|')),
        ((-1,  0), ('F', 'L', '-')),
        (( 0,  1), ('J', 'L', '|'))
    ]

    fills_raw = {
        ('L', 'U'): 'J',
        ('L', 'R'): '-',
        ('L', 'D'): '7',
        ('U', 'L'): 'J',
        ('U', 'R'): 'L',
        ('U', 'D'): '|',
        ('R', 'L'): '-',
        ('R', 'U'): 'L',
        ('R', 'D'): 'F',
        ('D', 'L'): '7',
        ('D', 'U'): '|',
        ('D', 'R'): 'F',
    }

    dir_map = {'R': ( 1,  0), 'U': ( 0, -1), 'L': (-1,  0), 'D': ( 0,  1)}

    fills = {tuple(dir_map[s] for s in k):v for k,v in fills_raw.items()}

    # print(fills)

    acc = 0
    while True:
        next_unknowns = []
        for pos in unknowns:
            strong_neighbors = []
            weak_neighbors = []
            for d, valid in valid_dirs:
                n = vadd(pos, d)
                if n not in grid:
                    continue
                n_c = grid[n]
                if n_c == '#':
                    continue
                if n_c in valid:
                    strong_neighbors.append((n, n_c, d))
                    weak_neighbors.append((n, n_c, d))
                elif n_c == '.':
                    weak_neighbors.append((n, n_c, d))

            if len(strong_neighbors) == 2:
                # print(pos, 'has 2 neighbors', strong_neighbors)
                n_dirs = tuple(n[2] for n in strong_neighbors)

                grid[pos] = fills[n_dirs]
                acc += 1
                continue

            if len(weak_neighbors) == 2:
                n_dirs = tuple(n[2] for n in weak_neighbors)

                grid[pos] = fills[n_dirs]
                acc += 1

                continue

            next_unknowns.append(pos)

        # print('filled in', acc, 'unknowns')

        # print_2d(' ', grid)

        if unknowns == next_unknowns:
            break
        unknowns = next_unknowns

    return grid


def calculate_cost(grid):
    cost_map = {'|': 2, '-': 3, 'F': 5, '7':7, 'L': 11, 'J': 13}

    acc = 0
    for (x,y), tile in grid.items():
        if tile not in cost_map:
            continue

        base = cost_map[tile]
        acc += base * (1 + y + (x*1000))
    return acc


def p1():
    grid, inverse, unique = parse_grid(ignore=None)

    grid = find_deterministic(grid, inverse)

    return calculate_cost(grid)


def p2():
    die()


if __name__ == '__main__':
    setday(9)

    print('part1:', p1())
    print('part2:', p2())
