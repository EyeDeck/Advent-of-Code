from aoc import *


def wbfs(src, tgt, edges):
    # slightly mutilated my library function because I only want the cost, not the path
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

    @memo
    def get_doorways(room_id):
        min_x, min_y, max_x, max_y = grid_bounds(mundane_rooms[room_id])
        l = (0, max_x // 2)
        r = (max_x, max_x // 2)
        u = (max_x // 2, 0)
        d = (max_x // 2, max_y)

        return [r, u, l, d]

    for i in range(0, len(data), 3):
        label = data[i].split(' ')[1].strip('":')
        recursive_room, _, _ = parse_grid_raw(data[i + 1].split('\n'))
        mundane_room, _, _ = parse_grid_raw(data[i + 2].split('\n'))
        recursive_rooms[label] = recursive_room
        mundane_rooms[label] = mundane_room

        doorways = get_doorways(label)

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

        for i, start in enumerate(doorways):
            start_list = []
            costs.append(start_list)
            for j, end in enumerate(doorways):
                if start == end:
                    start_list.append(None)
                    continue

                path = bfs(start, end, neighbors)
                if path is None:
                    start_list.append(None)
                else:
                    start_list.append(len(path))

        traversal_costs[label] = costs

    opposites = {0: 2, 1: 3, 2: 0, 3: 1}

    for depth in range(9):
        print(f"Depth {depth} T width: {traversal_costs['T'][2][0] - 1}")

        new_costs = {}
        for label, room in recursive_rooms.items():

            doorways = get_doorways(label)

            def get_neighbors(node):
                actual_pos, direction = node
                tile = room[actual_pos]
                ns = []
                for i in range(4):
                    if i == direction:
                        n_pos = vadd(actual_pos, DIRS[i])
                        if n_pos not in room:
                            continue
                        ns.append(((n_pos, opposites[i]), 0))
                    else:
                        traversal_cost = traversal_costs[tile][direction][i]
                        if traversal_cost is None:
                            continue
                        ns.append(((actual_pos, i), traversal_cost))
                return ns

            costs = []
            for i, start in enumerate(doorways):
                start_list = []
                costs.append(start_list)
                for j, end in enumerate(doorways):
                    if start == end:
                        start_list.append(None)
                        continue

                    start_list.append(wbfs((start, i), (end, j), get_neighbors))

            new_costs[label] = costs

        traversal_costs = new_costs

    return traversal_costs['T'][2][0] - 1


if __name__ == '__main__':
    setday(12)

    print('part1:', p1())
