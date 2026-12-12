from aoc import *


def p1():
    mazes = [parse_grid_raw(data.split('\n')) for data in parse_double_break()]

    maze_totals = []
    for maze in mazes:
        grid, inverse, unique = maze

        if verbose:
            print_2d(' ', grid)

        robots = inverse['@']
        for pos in robots:
            grid[pos] = '.'

        shelters = inverse['S']
        for pos in shelters:
            grid[pos] = '.'

        neighbors = {}
        for pos, tile in grid.items():
            if tile != '.':
                continue
            pos_neighbors = []
            for d in DIRS:
                neighbor = vadd(pos, d)
                if neighbor in grid and grid[neighbor] == '.':
                    pos_neighbors.append(neighbor)
            neighbors[pos] = pos_neighbors

        acc = 0
        for robot, shelter in zip(robots, inverse['S']):
            path = bfs(robot, shelter, neighbors)
            acc += len(path) - 1
        maze_totals.append(acc)

    return math.prod(maze_totals)


def p2():
    mazes = [parse_grid_raw(data.split('\n')) for data in parse_double_break()]

    def get_neighbors(cur):
        neighbors = []
        for d in DIRS:
            robot_set = []
            for robot in cur:
                n = vadd(robot, d)
                if grid[n] == '.':
                    robot_set.append(n)
                else:
                    robot_set.append(robot)
            neighbors.append((tuple(robot_set), 1))
        return neighbors

    def heuristic(robots, tgts):
        return max(bfs_m(a, b) for a, b in zip(robots, tgts))

    maze_totals = []
    for maze in mazes:
        grid, inverse, unique = maze

        single_neighbors = {}
        for pos, tile in grid.items():
            if tile == '#':
                continue
            pos_neighbors = []
            for d in DIRS:
                neighbor = vadd(pos, d)
                if neighbor in grid and grid[neighbor] != '#':
                    pos_neighbors.append(neighbor)
            single_neighbors[pos] = pos_neighbors

        @memo
        def bfs_m(src, tgt):
            if src == tgt:
                return 0
            else:
                return len(bfs(src, tgt, single_neighbors))

        robots = tuple(inverse['@'])
        for pos in robots:
            grid[pos] = '.'

        shelters = tuple(inverse['S'])
        for pos in shelters:
            grid[pos] = '.'

        if verbose:
            print_2d('  ', grid, {k: i for i, k in enumerate(robots)}, {k: i for i, k in enumerate(shelters)})

        path = astar(robots, shelters, get_neighbors, heuristic)

        maze_totals.append(len(path) - 1)

    return math.prod(maze_totals)


if __name__ == '__main__':
    setday(10)

    print('part1:', p1())
    print('part2:', p2())
