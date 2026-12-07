from z3 import *
from aoc import *


def z3_this_nonsense(tgt):
    data = parse_lines()

    solver = Solver()

    points = {}
    def fetch_point(label):
        if label not in points:
            points[label] = (Real(f'{label}_x'), Real(f'{label}_y'))
        return points[label]

    for line in data:
        parts = line.split()
        a = fetch_point(parts[0])

        if parts[2] == 'at':             # a is at x,y
            x, y = get_ints(parts[3])

            solver.add(a[0] == x)
            solver.add(a[1] == y)

        elif parts[2] == 'between':      # a is between b and c
            b = fetch_point(parts[3])
            c = fetch_point(parts[5])

            solver.add(a[0]*2 == b[0] + c[0])
            solver.add(a[1]*2 == b[1] + c[1])

        else:                            # a is x,y from b
            x, y = get_ints(parts[2])

            b = fetch_point(parts[-1])

            solver.add(a[0] == b[0] + x)
            solver.add(a[1] == b[1] + y)

    assert solver.check() == sat

    model = solver.model()
    solution = [model[i].as_fraction() for i in points[tgt]]

    if verbose:
        from PIL import Image

        compression = (50,50)

        point_set = set()
        for point in points.values():
            point_set.add(tuple(math.floor(model[i].as_fraction()) for i in point))

        min_bounds = (min(point_set)[0]+1, min(point_set, key=lambda x:x[1])[1]+1)
        offset = vmul((-1,-1), min_bounds)
        point_set = {vidiv(vadd(p, offset), compression) for p in point_set}
        max_bounds = (max(point_set)[0]+1, max(point_set, key=lambda x:x[1])[1]+1)

        canvas = Image.new('RGB', max_bounds, color='black')
        for point in point_set:
            canvas.putpixel(point, (255, 255, 255))

        tgt_coord = vidiv(vadd((model[i].as_long() for i in points[tgt]), offset), compression)
        canvas.putpixel(tgt_coord, (255, 0, 0))

        canvas.save(f'd7-{tgt}.png')

    return ','.join(str(i) for i in solution)


if __name__ == '__main__':
    setday(7)

    print('part1:', z3_this_nonsense('SHOVEL'))
    print('part2:', z3_this_nonsense('X'))
