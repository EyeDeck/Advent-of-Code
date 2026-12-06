import itertools
import networkx as nx
from aoc import *


def p1():
    data = parse_lines()

    G = nx.Graph()

    for line in data:
        light_id, ends = line.split('-')
        for end in ends.split(','):
            G.add_edge(light_id, end)

    return nx.center(G)[0]

def p2():

    data = parse_lines()

    G = nx.Graph()

    for line in data:
        light_id, ends = line.split('-')
        for end in ends.split(','):
            G.add_edge(int(light_id), int(end))

    fixed_pos = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    corners = [node for node in G.nodes() if G.degree(node) == 2]

    corners.sort()

    tl = corners[0]

    tl_to_others = [(nx.shortest_path_length(G, source=tl, target=x), x) for x in corners[1:]]
    tl_to_others.sort()

    tr = tl_to_others[0][1]
    width = tl_to_others[0][0]

    bl = tl_to_others[1][1]
    height = tl_to_others[1][0]

    br = tl_to_others[2][1]

    positions_inv = {tl:(0,0), tr:(width, 0), bl:(0, height), br:(width, height)}
    positions = {v:k for k, v in positions_inv.items()}

    upper_path = nx.shortest_path(G, tl, tr)
    lower_path = nx.shortest_path(G, bl, br)

    for x, node in enumerate(upper_path):
        positions[(x, 0)] = node

    for x, node in enumerate(lower_path):
        positions[(x, height)] = node

    for y, (top, bottom) in enumerate(zip(upper_path, lower_path)):
        for x, node in enumerate(nx.shortest_path(G, top, bottom)):
            positions[(x, y)] = node

    if verbose:
        print_2d('    .', positions)

    positions_inv = {v:k for k, v in positions.items()}

    for rot, flip in itertools.product([0,90,180,270], [False,True]):

        important_coords = positions_inv[2026], positions_inv[1], positions_inv[2], positions_inv[3]

        important_coords = [rotate_point_around_origin(*coord, 0, 0, rot) for coord in important_coords]
        if flip:
            important_coords = [(y,x) for x, y in important_coords]

        translation = vsub(fixed_pos[1], important_coords[1])

        important_coords = [vadd(translation, coord) for coord in important_coords]

        if important_coords[2] == fixed_pos[2] and important_coords[3] == fixed_pos[3]:
            return f'{important_coords[0][0]},{important_coords[0][1]}'

    return die()


if __name__ == '__main__':
    setday(6)

    print('part1:', p1())
    print('part2:', p2())
