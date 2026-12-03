# 193354 posted his library one time, so I copied the entire thing
# I've since edited it a fair bit, but credit still goes to that good lad

import math
import string
import heapq
import re
import sys
from collections import defaultdict, deque
from functools import lru_cache
import operator
from operator import itemgetter

# setday(n)
# parselines(function_to_run_each_line_through=None)
# parsegrid()
# print_2d(padding, *dicts, constrain=(-256, -256, 256, 256)):
# print_2d_repl(padding, *dicts, constrain=(-256, -256, 256, 256)):
# INF = sys.maxsize
# @memo
# splat(f)
# bfs(src, tgt, {n1: [n2, n3, n4]})
# wbfs(src, tgt, edge_func)
# astar(src, tgt, edge_func, heur_func)
# ccs(srcs, neigh_func, filt_func?)
# Dedup().seen(x)
# mkcls('Name', f1=v1, f2=v2, ...)

INF = sys.maxsize

_PROBLEM = None

fst = lambda x: x[0]
snd = lambda x: x[1]
nth = lambda n: lambda x: x[n]

memo = lru_cache(maxsize=None)
memo1m = lru_cache(maxsize=2 ** 20)

verbose = '-v' in sys.argv or '--verbose' in sys.argv


def setday(n):
    global _PROBLEM
    assert isinstance(n, int), 'quest must be int, not %s' % (type(n),)
    assert n > 0, 'you forgot to set the quest again!'
    assert _PROBLEM is None, 'setquest() multiple times'
    _PROBLEM = n


class open_default(object):
    def __init__(self):
        if len(sys.argv) > 1 and sys.argv[1][1] != '-':
            self.fn = sys.argv[1]
        else:
            self.fn = f'd{_PROBLEM}.txt'

    def __enter__(self):
        try:
            self.file = open(self.fn)
        except FileNotFoundError:
            open(self.fn, 'a').close()
            self.file = open(self.fn)
        return self.file

    def __exit__(self, *args):
        self.file.close()


def get_ints(s):
    return [int(i) for i in re.findall(r'-?[0-9]+', s)]


def parse_lines(file_handle=None, func=None):
    if file_handle is None:
        file_handle = open_default()

    with file_handle as file:
        file.seek(0)
        if not file.read(1):
            return None
        file.seek(0)

        if func:
            return [func(line.strip('\r\n')) for line in file]
        else:
            return [line.strip('\r\n') for line in file]


def parse_double_break(file_handle=None):
    if file_handle is None:
        file_handle = open_default()

    with file_handle as file:
        return file.read().split('\n\n')


def parse_grid(file_handle=None, ignore=None):
    if file_handle is None:
        file_handle = open_default()

    return parse_grid_raw(parse_lines(file_handle), ignore)


def parse_grid_raw(data, ignore=None):
    grid = {}
    inverse = defaultdict(list)
    unique = {}
    non_unique = set()

    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if ignore is None or c not in ignore:
                grid[x, y] = c

                inverse[c].append((x, y))

                if c in unique:
                    del unique[c]
                    non_unique.add(c)
                elif c not in non_unique:
                    unique[c] = (x, y)

    return grid, inverse, unique


def print_2d(padding, *dicts, constrain=(-256, -256, 256, 256)):
    print_2d_repl(padding, *([v, {}] for v in dicts), constrain=constrain)


def print_2d_repl(padding, *dicts, constrain=(-256, -256, 256, 256)):
    points = []
    for d in dicts:
        points.extend([k for k, v in d[0].items() if isinstance(k, tuple)])
    from operator import itemgetter
    bounds = max(constrain[0], min(points, key=itemgetter(0))[0]), max(constrain[1], min(points, key=itemgetter(1))[1]), \
             min(constrain[2], max(points, key=itemgetter(0))[0]), min(constrain[3], max(points, key=itemgetter(1))[1])
    for y in range(bounds[1], bounds[3] + 1):
        for x in range(bounds[0], bounds[2] + 1):
            c = padding
            for i in range(len(dicts) - 1, -1, -1):
                d, repl = dicts[i]
                if (x, y) in d:
                    c = d[x, y]
                    c = repl[c] if c in repl else str(c)
                    c = c + padding[len(c):] if len(c) < len(padding) else c[:len(padding)]
                    break
            print(c, end='')
        print()


def grid_bounds(d):
    return min(d, key=itemgetter(0))[0], min(d, key=itemgetter(1))[1], \
           max(d, key=itemgetter(0))[0], max(d, key=itemgetter(1))[1]


def rotate_point_around_origin(x, y, origin_x, origin_y, angle, clockwise=True):
    offset_x = x - origin_x
    offset_y = y - origin_y
    if angle % 90 == 0:
        if angle == 180:
            offset_x *= -1
            offset_y *= -1
        else:
            offset_x, offset_y = offset_y, offset_x
            if clockwise:
                if angle == 90:
                    offset_y *= -1
                elif angle == 270:
                    offset_x *= -1
            else:
                if angle == 90:
                    offset_x *= -1
                elif angle == 270:
                    offset_y *= -1
        return offset_x + origin_x, offset_y + origin_y
    else:
        die('only 90° angles')


def vadd(a, b):
    return tuple(c1 + c2 for c1, c2 in zip(a, b))


def vsub(a, b):
    return tuple(c1 - c2 for c1, c2 in zip(a, b))


def vmul(a, b):
    if isinstance(a, (int, float)):
        return tuple(a * c2 for c2 in b)
    elif isinstance(b, (int, float)):
        return tuple(c1 * b for c1 in a)
    else:
        return tuple(c1 * c2 for c1, c2 in zip(a, b))


def vdiv(a, b):
    if isinstance(a, (int, float)):
        return tuple(a / c2 for c2 in b)
    elif isinstance(b, (int, float)):
        return tuple(c1 / b for c1 in a)
    else:
        return tuple(c1 / c2 for c1, c2 in zip(a, b))

def vidiv(a, b):
    if isinstance(a, (int, float)):
        return tuple(a // c2 for c2 in b)
    elif isinstance(b, (int, float)):
        return tuple(c1 // b for c1 in a)
    else:
        return tuple(c1 // c2 for c1, c2 in zip(a, b))


def vmod(a, b):
    if isinstance(a, (int, float)):
        return tuple(a % c2 for c2 in b)
    elif isinstance(b, (int, float)):
        return tuple(c1 % b for c1 in a)
    else:
        return tuple(c1 % c2 for c1, c2 in zip(a, b))


def vdot(a, b):
    return sum(c1 * c2 for c1, c2 in zip(a, b))


def vmag2(a):
    """Magnitude"""
    return sum(c * c for c in a)


def vdist2(a, b):
    """Distance"""
    return vmag2(vsub(a, b))


def vmagm(a):
    """Magnitude, measured in Manhattan distance"""
    return sum(abs(c) for c in a)


def vdistm(a, b):
    """Manhattan distance"""
    return vmagm(vsub(a, b))


# starting from east, running ccw
DIRS = [
    (1, 0),
    (0, -1),
    (-1, 0),
    (0, 1),
]

DIAGDIRS = [
    (1, 0),
    (1, -1),
    (0, -1),
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, 1),
    (1, 1),
]

HEXDIRS = [
    (0, 1, -1),
    (-1, 1, 0),
    (-1, 0, 1),
    (0, -1, 1),
    (1, -1, 0),
    (1, 0, -1),
]


def hexdist(a, b):
    x1, y1, z1 = a
    x2, y2, z2 = b
    return (abs(x1 - x2) + abs(y1 - y2) + abs(z1 - z2)) // 2



class EqOp:
    """
    # I had a really stupid idea once

    IF you have some function where you pass a value that's tested against with `==`
    like for example you have a function like
    ```
    def is_exactly_five(n):
        return n == 5
    ```

    then you could call that with


    """

    _OPS = {
        'gt': operator.gt, '>': operator.gt,
        'ge': operator.ge, 'gte': operator.ge, '>=': operator.ge,
        'lt': operator.lt, '<': operator.lt,
        'le': operator.le, 'lte': operator.le, '<=': operator.le,
        'eq': operator.eq, '==': operator.eq,
        'ne': operator.ne, '!=': operator.ne,
    }

    _SYMBOLS = {
        operator.gt: '>',
        operator.ge: '>=',
        operator.lt: '<',
        operator.le: '<=',
        operator.eq: '==',
        operator.ne: '!=',
    }

    def __init__(self, op, target):
        if isinstance(op, str):
            if op not in self._OPS:
                raise ValueError(f'Unknown operator string: {op!r}')
            self.op = self._OPS[op]
        elif callable(op):
            self.op = op
        else:
            raise TypeError('op must be a string alias or a callable')

        self.target = target
        self._matched_val = None

    def __eq__(self, other):
        if isinstance(other, type(self.target)) and self.op(other, self.target):
            self._matched_val = other
            return True
        return False

    def __hash__(self):
        val = self._matched_val if self._matched_val is not None else self.target
        return hash(val)

    def __repr__(self):
        op_label = self._SYMBOLS.get(self.op, getattr(self.op, '__name__', repr(self.op)))
        matched = f' [matched: {self._matched_val!r}]' if self._matched_val is not None else ''
        return f'EqOp({op_label!r}, {self.target!r}){matched}'


def pregen_neighbors(grid, offsets, blacklist=None, whitelist=None):
    allow_missing = True if (whitelist and None in whitelist) else False
    neighbors = {}
    for point in grid:
        point_neighbors = []
        for offset in offsets:
            potential_neighbor = vadd(offset, point)
            if potential_neighbor not in grid:
                if allow_missing:
                    point_neighbors.append(potential_neighbor)
                else:
                    continue
            elif blacklist and grid[potential_neighbor] in blacklist:
                continue
            elif not whitelist or grid[potential_neighbor] in whitelist:
                point_neighbors.append(potential_neighbor)
        neighbors[point] = point_neighbors
    return neighbors


def bfs(src, tgt, neighbors):
    q = deque([src])

    parent = {}

    while q:
        cur = q.popleft()
        if cur == tgt:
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
            break

        for (n, ncost) in edges(cur):
            if n in parent:
                continue
            heapq.heappush(q, (cost + ncost, n, cur))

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
    """Find a path from `src` to `tgt`.  `edges` takes a node label and returns
    a list of `(node, cost)` pairs.  `heur` takes a pair of node labels and
    returns an estimated cost to move between them."""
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


def sorted_dict(d, key=None):
    return {k: d[k] for k in sorted(d, key=key)}


def sorted_vals(d):
    return sorted_dict(d, key=d.get)


def die(msg='the impossible happened'):
    raise RuntimeError(msg)


def bresenham(a, b):
    """
    Make a list of coordinates in a line from a to b using Bresenham's line algorithm
    """
    x0, y0 = a
    x1, y1 = b

    points = []
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    while True:
        points.append((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
    return points


def merge_ranges(ranges):
    """merges list of overlapping or adjacent ranges
    ranges are inclusive tuples, e.g. [(1,3),(4,6),(8,10)] -> [(1,6),(8,10)]"""
    ranges = sorted(ranges, key=lambda x: x[0])
    merged = []
    a_start, a_end = ranges[0]
    for b_start, b_end in ranges[1:]:
        if b_start <= a_end + 1:
            a_end = max(a_end, b_end)
        else:
            merged.append((a_start, a_end))
            a_start, a_end = b_start, b_end
    merged.append((a_start, a_end))
    return merged


def intersect_ranges(a, b, normalize=True):
    """return list of intersections of two lists of ranges
    e.g. a=[(0,3), (5,6), (8,10)], b=[(1,1), (3,4), (6,9)] -> [(1,1),(3,3),(6,6),(8,9)]"""
    if normalize:
        a = merge_ranges(a)
        b = merge_ranges(b)

    i, j = 0, 0
    out = []
    while i < len(a) and j < len(b):
        a_start, a_end = a[i]
        b_start, b_end = b[j]
        start = max(a_start, b_start)
        end = min(a_end, b_end)
        if start <= end:
            out.append((start, end))
        if a_end < b_end:
            i += 1
        elif a_end > b_end:
            j += 1
        else:
            i += 1
            j += 1
    return out


def perfect_matchings(elements):
    """generates all unique sets of perfect matchings, one at a time
    a perfect matching pairs each element with 1 other element
    input list must be an even length
    e.g. perfect_matchings([1,2,3,4]) -> [(1, 2), (3, 4)], then [(1, 3), (2, 4)], then [(1, 4), (2, 3)]"""
    if len(elements) % 2 != 0:
        die()

    def _match(pool):
        if not pool:
            yield []
            return

        first = pool[0]
        for i in range(1, len(pool)):
            pair = (first, pool[i])
            remaining = pool[1:i] + pool[i + 1:]
            for rest in _match(remaining):
                yield [pair] + rest

    return _match(elements)


def base_repr(number, base=2, padding=0):
    """
    literally lifted verbatim from numpy: https://github.com/numpy/numpy/blob/v1.14.2/numpy/core/numeric.py
    """
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if base > len(digits):
        raise ValueError("Bases greater than 36 not handled in base_repr.")
    elif base < 2:
        raise ValueError("Bases less than 2 not handled in base_repr.")

    num = abs(number)
    res = []
    while num:
        res.append(digits[num % base])
        num //= base
    if padding:
        res.append('0' * padding)
    if number < 0:
        res.append('-')
    return ''.join(reversed(res or '0'))
