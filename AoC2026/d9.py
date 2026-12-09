import random
from collections import Counter

import networkx as nx

from aoc import *


def find_deterministic(grid, unknowns):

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

    grid = find_deterministic(grid, inverse['.'])

    return calculate_cost(grid)


def nxify(grid):
    dir_map = {'R': (1, 0), 'U': (0, -1), 'L': (-1, 0), 'D': (0, 1)}

    G = nx.Graph()
    for pos, tile in grid.items():
        if tile == '#':
            continue
        G.add_node(pos, tile=tile)
        neighbors = []
        match tile:
            case '|':
                neighbors = ['U', 'D']
            case '-':
                neighbors = ['L', 'R']
            case 'F':
                neighbors = ['R', 'D']
            case '7':
                neighbors = ['L', 'D']
            case 'L':
                neighbors = ['U', 'R']
            case 'J':
                neighbors = ['U', 'L']
            case _:
                continue
        for n in neighbors:
            p = vadd(pos, dir_map[n])
            G.add_edge(pos, p)
    return G


def check_for_cycles(graph):
    # print(nx.cycle_basis(graph))
    # return len(nx.cycle_basis(graph)) > 1
    if nx.is_connected(graph) and all(d == 2 for _, d in graph.degree()):
        return True, True
    else:
        return nx.cycle_basis(graph), False


def p2():
    grid, inverse, unique = parse_grid(ignore=None)

    grid = find_deterministic(grid, inverse['.'])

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

    fills_inv = {v:k for k,v in fills.items()}
    fills_inv['.'] = tuple(d for d in DIRS)

    print(fills)
    print(fills_inv)

    def find_valid_replacement(grid):
        unknowns = set(k for k, v in grid.items() if v == '.')
        # print(unknowns)

        # speeds it up by A LOT compared to doing a fixed order
        shuffled = list(unknowns)
        random.shuffle(shuffled)

        for unknown in shuffled:
            candidate_ct = 0
            has_cycle_ct = 0
            no_cycles = None
            for piece in ['F', 'L', '7', 'J', '-', '|']:
                # get the neighbors of the candidate piece
                neighbors = [vadd(unknown, d) for d in fills_inv[piece]]

                # make sure they don't fall outside the grid
                if any(n not in grid for n in neighbors):
                    continue

                # and make sure we're not pointing into a wall
                if '#' in [grid[n] for n in neighbors]:
                    continue

                # print(piece, 'neighbors:', neighbors, [grid[n] for n in neighbors])

                # now for each neighbor, check if they point back to the candidate piece
                back_ct = 0
                for n in neighbors:
                    direction_back = (unknown[0] - n[0], unknown[1] - n[1])
                    if direction_back in fills_inv[grid[n]]:
                        back_ct += 1

                if back_ct < 2:
                    continue

                candidate_ct += 1

                grid_copy = grid.copy()
                grid_copy[unknown] = piece

                find_deterministic(grid_copy, unknowns-{unknown,})

                as_graph = nxify(grid_copy)
                has_cycle, is_complete = check_for_cycles(as_graph)
                if is_complete:
                    return grid_copy
                if has_cycle:
                    has_cycle_ct += 1
                else:
                    no_cycles = grid_copy
            if has_cycle_ct == candidate_ct - 1:
                return no_cycles


    while True:
        grid = find_valid_replacement(grid)

        print_2d(' ', grid)

        counts = Counter(grid.values())

        if '.' in counts:
            print(counts['.'], 'remaining')
        else:
            return calculate_cost(grid)


if __name__ == '__main__':
    setday(9)

    # print('part1:', p1())
    print('part2:', p2())
