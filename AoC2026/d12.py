from aoc import *


def wbfs(src, tgt, edges):
    """Find a path from `src` to `tgt`.  `edges` takes a node label and returns
    a list of `(node, cost)` pairs."""
    q = [(0, src, None)]

    parent = {}

    while q:
        cost, cur, prev = heapq.heappop(q)
        if cur in parent:
            continue
        parent[cur] = prev
        if cur == tgt:
            return cost

        for (n, ncost) in edges(cur):
            if n in parent:
                continue
            heapq.heappush(q, (cost + ncost, n, cur))

    return None


def p1():
    data = parse_double_break()

    mundane_rooms = {}
    recursive_rooms = {}
    traversal_costs = {}

    # print(data)

    for i in range(0, len(data), 3):
        label = data[i].split(' ')[1].strip('":')
        recursive_room, _, _ = parse_grid_raw(data[i+1].split('\n'))
        mundane_room, _, _ = parse_grid_raw(data[i+2].split('\n'))
        recursive_rooms[label] = recursive_room
        mundane_rooms[label] = mundane_room

        # print('\nroom', label)
        # print_2d(' ', recursive_room)
        # print('---')
        # print_2d(' ', mundane_room)

        min_x, min_y, max_x, max_y = grid_bounds(mundane_room)
        l = (0, max_x//2)
        r = (max_x, max_x//2)
        u = (max_x//2, 0)
        d = (max_x//2, max_y)

        directions = [r,u,l,d]
        neighbors = {}
        for t_pos, tile in mundane_room.items():
            t_neighbors = []
            if tile != '.':
                continue
            for d in DIRS:
                n_pos = vadd(t_pos, d)
                if n_pos not in mundane_room or mundane_room[n_pos] == '#':
                    continue
                t_neighbors.append(n_pos)
            neighbors[t_pos] = t_neighbors

        costs = []

        for i, start in enumerate(directions):
            start_list = []
            costs.append(start_list)
            for j, end in enumerate(directions):
                if start == end:
                    start_list.append(None)
                    continue

                path = bfs(start, end, neighbors)
                if path is None:
                    start_list.append(None)
                else:
                    start_list.append(len(path))
        # print(costs)
        traversal_costs[label] = costs

    opposites = {0:2, 1:3, 2:0, 3:1}

    print('costs at start', traversal_costs)

    for depth in range(9):
        new_costs = {}
        for room_label, room_costs in traversal_costs.items():
            recursive_room = recursive_rooms[room_label]

            min_x, min_y, max_x, max_y = grid_bounds(recursive_room)
            l = (0, max_x // 2)
            r = (max_x, max_x // 2)
            u = (max_x // 2, 0)
            d = (max_x // 2, max_y)

            directions = [r, u, l, d]

            def get_neighbors(node):
                actual_pos, direction = node
                tile = recursive_room[actual_pos]
                ns = []
                for i in range(4):
                    opposite = opposites[i]
                    adj_pos = vadd(actual_pos, DIRS[i])
                    if adj_pos not in recursive_room:
                        continue
                    traversal_cost = traversal_costs[tile][direction][i]
                    if traversal_cost is None:
                        # print('oop its none')
                        continue
                    # print('the traversal cost', traversal_cost)
                    ns.append( ((adj_pos, opposite), traversal_cost) )
                # print('neighbors:', ns)
                return ns

            def get_neighbors(node):
                actual_pos, direction = node
                tile = recursive_room[actual_pos]
                ns = []
                for i in range(4):
                    if i == direction:
                        # actually another tile
                        n_pos = vadd(actual_pos, DIRS[i])
                        if n_pos not in recursive_room:
                            continue
                        ns.append(((n_pos, opposites[i]), 0))
                    else:
                        traversal_cost = traversal_costs[tile][direction][i]
                        if traversal_cost is None:
                            continue
                        ns.append(((actual_pos, i), traversal_cost))
                return ns

            costs = []
            for i, start in enumerate(directions):
                start_list = []
                costs.append(start_list)
                for j, end in enumerate(directions):
                    if start == end:
                        start_list.append(None)
                        continue

                    start_with_dir = (start, i)
                    end_with_dir = (end, j)
                    print('trying to get from', start_with_dir, 'to', end_with_dir)

                    path = wbfs(start_with_dir, end_with_dir, get_neighbors)
                    if path is None:
                        print('it just died with no path')
                        start_list.append(None)
                    else:
                        print('the path was', path)
                        start_list.append(path)
            # print(costs)
            new_costs[room_label] = costs

            print('room', room_label, 'costs:', room_costs)
            print('\tnew costs:', new_costs[room_label])
        traversal_costs = new_costs
        print(traversal_costs)
        input()


    return traversal_costs['T'][2][0] - 1

# 19^10 * smallest horizontal path = 165538788960627 / too low

if __name__ == '__main__':
    setday(12)

    print('part1:', p1())
