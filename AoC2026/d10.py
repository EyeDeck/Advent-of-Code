from aoc import *


def bfs(src, tgt, neighbors, grid):
    q = deque([src])

    parent = {}

    while q:
        cur = q.popleft()
        if grid[cur] == tgt:
            tgt = cur
            break

        for n in neighbors[cur]:
            if n in parent:
                continue
            parent[n] = cur
            q.append(n)

    if tgt not in parent:
        return None

    pos = tgt
    path = []
    while pos != src:
        path.append(pos)
        pos = parent[pos]
    path.append(src)
    path.reverse()
    return path


def astar(src, tgt, edges, heur):
    q = [(0, 0, src, None)]
    parent = {}

    while q:
        f, g, cur, prev = heapq.heappop(q)
        if cur in parent:
            continue
        parent[cur] = prev
        if cur == tgt:
            break

        for (n, w) in edges(cur):
            if n in parent:
                continue
            ng = g + w
            nh = heur(n, tgt)
            nf = ng + nh
            heapq.heappush(q, (nf, ng, n, cur))

    if tgt not in parent:
        return None

    pos = tgt
    path = []
    while pos != src:
        path.append(pos)
        pos = parent[pos]
    path.append(src)
    path.reverse()
    return path


def p1():
    mazes = [parse_grid_raw(data.split('\n')) for data in parse_double_break()]

    maze_totals = []
    for maze in mazes:
        grid, inverse, unique = maze
        print_2d(' ', grid)

        traversable = '.@S'
        neighbors = {}
        for pos, tile in grid.items():
            if tile not in traversable:
                continue
            pos_neighbors = []
            for d in DIRS:
                neighbor = vadd(pos, d)
                if neighbor in grid and grid[neighbor] in traversable:
                    pos_neighbors.append(neighbor)
            neighbors[pos] = pos_neighbors

        robots = inverse['@']
        for pos in robots:
            grid[pos] = '.'

        # print_2d(' ', grid)

        acc = 0
        for robot in robots:
            # print('in goes', robot)
            path = bfs(robot,'S', neighbors, grid)
            acc += len(path)-1
        maze_totals.append(acc)

        # print(neighbors)
    return math.prod(maze_totals)

def p2():
    mazes = [parse_grid_raw(data.split('\n')) for data in parse_double_break()]

    def get_neighbors(cur):
        neighbors = []
        for d in DIRS:
            robot_set = []
            for robot in cur:
                n = vadd(robot, d)
                if grid[n] in '.@S':
                    robot_set.append(n)
                else:
                    robot_set.append(robot)
            neighbors.append((tuple(robot_set), 1))
        return neighbors

    def heur(robots, tgts):
        return max(vdistm(a,b) for a,b in zip(robots, tgts))

    maze_totals = []
    for maze in mazes:
        grid, inverse, unique = maze
        print_2d(' ', grid)

        traversable = '.@S'
        neighbors = {}
        for pos, tile in grid.items():
            if tile not in traversable:
                continue
            pos_neighbors = []
            for d in DIRS:
                neighbor = vadd(pos, d)
                if neighbor in grid and grid[neighbor] in traversable:
                    pos_neighbors.append(neighbor)
            neighbors[pos] = pos_neighbors

        robots = inverse['@']
        for pos in robots:
            grid[pos] = '.'

        robots = tuple(robots)
        shelters = tuple(inverse['S'])
        # print(robots, shelters)
        print_2d('  ', grid, {k:i for i,k in enumerate(robots)}, {k:i for i,k in enumerate(shelters)})

        path = astar(robots, shelters, get_neighbors, heur)

        # print('len', len(path)-1)

        maze_totals.append(len(path)-1)

        # print(neighbors)
    return math.prod(maze_totals)



if __name__ == '__main__':
    setday(10)

    print('part1:', p1())
    print('part2:', p2())
