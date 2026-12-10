import random
from collections import Counter

from aoc import *


def find_deterministic(grid, unknowns):
    modified = {}

    acc = 0
    while True:
        next_unknowns = []
        for pos in unknowns:
            strong_neighbors = []
            weak_neighbors = []
            for d, valid in VALID_DIRS:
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
                n_dirs = tuple(n[2] for n in strong_neighbors)

                modified[pos] = grid[pos]

                grid[pos] = FILLS[n_dirs]
                acc += 1

                continue

            if len(weak_neighbors) == 2:
                n_dirs = tuple(n[2] for n in weak_neighbors)

                modified[pos] = grid[pos]

                grid[pos] = FILLS[n_dirs]
                acc += 1

                continue

            next_unknowns.append(pos)

        if unknowns == next_unknowns:
            break
        unknowns = next_unknowns

    return grid, modified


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

    grid, _ = find_deterministic(grid, inverse['.'])

    return calculate_cost(grid)


def check_for_cycles(grid, starts):
    points_to_check = set(starts)
    visited = set()

    while points_to_check:
        start = points_to_check.pop()
        frontier = [(start, None)]

        while frontier:
            cur, parent = frontier.pop()

            if cur in visited:
                continue

            visited.add(cur)

            for d in FILLS_INV[grid[cur]]:
                neighbor_pos = vadd(cur, d)

                if neighbor_pos == parent or neighbor_pos not in grid or grid[neighbor_pos] == '.':
                    continue

                if neighbor_pos in visited:
                    if len(visited) == len(grid):
                        return True, True
                    else:
                        return True, False
                points_to_check.discard(neighbor_pos)
                frontier.append((neighbor_pos, cur))
    return False, False


def p2():
    grid, inverse, unique = parse_grid(ignore=None)

    grid = {k:v for k,v in grid.items() if v != '#'}

    unknowns = set(inverse['.'])
    unknowns_ct = len(unknowns)

    grid, _ = find_deterministic(grid, unknowns)

    def find_valid_replacement(grid, unknowns):
        # shuffling the order of the checks speeds the entire program up by a factor of like 4-5
        shuffled = list(unknowns)
        random.shuffle(shuffled)

        for unknown in shuffled:
            candidate_ct = 0
            has_cycle_ct = 0
            no_cycles = None
            for piece in ['F', 'L', '7', 'J', '-', '|']:
                neighbors = [vadd(unknown, d) for d in FILLS_INV[piece]]

                if any(n not in grid for n in neighbors):
                    continue

                back_ct = 0
                for n in neighbors:
                    direction_back = (unknown[0] - n[0], unknown[1] - n[1])
                    if direction_back in FILLS_INV[grid[n]]:
                        back_ct += 1

                if back_ct < 2:
                    continue

                candidate_ct += 1

                grid[unknown] = piece

                grid, modified = find_deterministic(grid, unknowns-{unknown,})
                modified[unknown] = '.'

                has_cycle, is_complete = check_for_cycles(grid, modified.keys())

                if is_complete:
                    return grid, modified
                if has_cycle:
                    has_cycle_ct += 1
                else:
                    no_cycles = {k:grid[k] for k in modified.keys()}

                grid.update(modified)

            if has_cycle_ct == candidate_ct - 1:
                grid.update(no_cycles)
                return grid, no_cycles

    while True:
        grid, unknowns_eliminated = find_valid_replacement(grid, unknowns)

        unknowns -= set(unknowns_eliminated)
        unknowns_ct -= len(unknowns_eliminated)

        if unknowns:
            print(unknowns_ct, 'remaining', end='   \r')
        else:
            return calculate_cost(grid)


if __name__ == '__main__':
    setday(9)

    VALID_DIRS = [
        (( 1,  0), ('7', 'J', '-')),
        (( 0, -1), ('7', 'F', '|')),
        ((-1,  0), ('F', 'L', '-')),
        (( 0,  1), ('J', 'L', '|'))
    ]

    FILLS_RAW = {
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

    DIR_MAP = {'R': ( 1,  0), 'U': ( 0, -1), 'L': (-1,  0), 'D': ( 0,  1)}

    FILLS = {tuple(DIR_MAP[s] for s in k):v for k,v in FILLS_RAW.items()}

    FILLS_INV = {v:k for k,v in FILLS.items()}
    FILLS_INV['.'] = tuple(d for d in DIRS)

    print('part1:', p1())
    print('part2:', p2())
