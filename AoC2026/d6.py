import itertools

import networkx as nx
import matplotlib.pyplot as plt

from aoc import *


def p1():
    acc = 0
    data = parse_lines()
    # data = parse_lines(func=get_ints)
    # data = parse_double_break()
    # grid, inverse, unique = parse_grid(ignore=None)

    G = nx.Graph()

    for line in data:
        light_id, ends = line.split('-')
        for end in ends.split(','):
            G.add_edge(light_id, end)

    # pos = nx.spring_layout(G, iterations=1000)
    #
    # nx.draw_networkx(G, pos=pos, node_color='skyblue', font_weight='bold')
    #
    # plt.show()

    return nx.center(G)[0]


def p2():

    data = parse_lines()

    G = nx.Graph()

    for line in data:
        light_id, ends = line.split('-')
        for end in ends.split(','):
            G.add_edge(int(light_id), int(end))

    fixed_pos = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    starting_pos = {}
    for node in G.nodes():
        closest = min(
            (nx.shortest_path_length(G, source=node, target=1), 1),
            (nx.shortest_path_length(G, source=node, target=2), 2),
            (nx.shortest_path_length(G, source=node, target=3), 3),
        )
        starting_pos[node] = fixed_pos[closest[1]]
    starting_pos |= fixed_pos

    pos = nx.spring_layout(G, iterations=1000, pos=fixed_pos, fixed=[1,2,3], k=1)

    nx.draw_networkx(G, pos=pos, node_color='skyblue', font_weight='bold')

    plt.show()

    center = nx.center(G)[0]


    return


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

    # closest_corners = []
    # for node in corners:
    #     closest = min(
    #         (nx.shortest_path_length(G, source=node, target=1), 1),
    #         (nx.shortest_path_length(G, source=node, target=2), 2),
    #         (nx.shortest_path_length(G, source=node, target=3), 3),
    #     )
    #     closest_corners.append((closest, node))
    # closest_corners.sort()
    #
    # print(closest_corners)

    tl = corners[0]

    first_to_others = [(nx.shortest_path_length(G, source=tl, target=x), x) for x in corners[1:]]
    first_to_others.sort()
    # print(first_to_others)

    tr = first_to_others[0][1]
    width = first_to_others[0][0]

    bl = first_to_others[1][1]
    height = first_to_others[1][0]

    br = first_to_others[2][1]

    positions_inv = {tl:(0,0), tr:(width, 0), bl:(0, height), br:(width, height)}
    positions = {v:k for k, v in positions_inv.items()}
    # print(positions)

    upper_path = nx.shortest_path(G, tl, tr)
    lower_path = nx.shortest_path(G, bl, br)

    for x, node in enumerate(upper_path):
        positions[(x, 0)] = node

    for x, node in enumerate(lower_path):
        positions[(x, height)] = node

    for y, (top, bottom) in enumerate(zip(upper_path, lower_path)):
        for x, node in enumerate(nx.shortest_path(G, top, bottom)):
            positions[(x, y)] = node

    print_2d('     ', positions)

    positions_inv = {v:k for k, v in positions.items()}

    for rot, flip in itertools.product([0,90,180,270], [False,True]):
        print(rot, flip)
        important_coords = positions_inv[1], positions_inv[2], positions_inv[3], positions_inv[2026]

        important_coords = [rotate_point_around_origin(*coord, 0, 0, rot) for coord in important_coords]
        if flip:
            important_coords = [(y,x) for x, y in important_coords]

        one_diff = vsub((47,30), important_coords[0])

        important_coords = [vadd(one_diff, coord) for coord in important_coords]

        print(important_coords, one_diff)

        if important_coords[1] == (29,59) and important_coords[2] == (56,35):
            return important_coords[3]

    return


if __name__ == '__main__':
    setday(6)

    # print('part1:', p1())
    print('part2:', p2())
