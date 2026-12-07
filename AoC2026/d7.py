from PIL import Image

from z3 import *

from aoc import *


def p1():
    data = parse_lines()

    locations = {}

    next_data = []
    for line in data:
        parts = line.split()
        a = parts[0]
        if parts[2] == 'at':         # HQ is at 16286,14946
            locations[a] = tuple(get_ints(parts[3]))
        else:
            next_data.append(line)
    data = next_data

    while data:
        next_data = []
        for line in data:
            parts = line.split()
            a = parts[0]
            if parts[2] == 'between':  # JVBFD is between HK and WGSGDH
                b, c = parts[3], parts[5]
                if b in locations and c in locations:
                    locations[a] = vidiv(vadd(locations[b], locations[c]), (2,2))
                else:
                    next_data.append(line)
            else:                        # QHCN is -206,-74 from VVD
                b = parts[4]
                if b in locations:
                    locations[a] = vadd(locations[b], get_ints(parts[2]))
                else:
                    next_data.append(line)

        if data == next_data:
            break
        else:
            data = next_data


    # print(locations, '\n\n', data)



    return f"{locations['SHOVEL'][0]},{locations['SHOVEL'][1]}"


def p2():
    data = parse_lines()

    locations = {}

    next_data = []
    for line in data:
        parts = line.split()
        a = parts[0]
        if parts[2] == 'at':         # HQ is at 16286,14946
            locations[a] = tuple(get_ints(parts[3]))
        else:
            next_data.append(line)
    data = next_data

    print(len(locations), 'absolute positions set,', len(data), 'remain')

    while data:
        next_data = []
        ops = 0
        for line in data:
            parts = line.split()

            if parts[2] == 'between':  # JVBFD is between HK and WGSGDH

                a, b, c = parts[3], parts[0], parts[5]
                a_in, b_in, c_in = a in locations, b in locations, c in locations
                if a_in and c_in:
                    a_pos, c_pos = locations[a], locations[c]
                    locations[b] = vidiv(vadd(a_pos, c_pos), (2,2))

                    ops += 1
                elif a_in and b_in:
                    a_pos, b_pos = locations[a], locations[b]
                    locations[c] = vadd(b_pos, vsub(b_pos, a_pos))
                    print(f'a {a_pos} and b {b_pos} known so c={locations[c]}?')

                    assert vidiv(vadd(locations[a], locations[c]), (2, 2)) == locations[b]

                    ops += 1
                elif b_in and c_in:
                    b_pos, c_pos = locations[b], locations[c]
                    locations[a] = vadd(b_pos, vsub(b_pos, c_pos))
                    print(f'b {b_pos} and c {c_pos} known so a={locations[a]}?')

                    assert vidiv(vadd(locations[a], locations[c]),(2,2)) == locations[b]

                    ops += 1
                else:
                    next_data.append(line)
            else:                        # QHCN is -206,-74 from VVD
                assert get_ints(parts[2])

                a, b = parts[0], parts[4]
                if b in locations:
                    locations[a] = vadd(locations[b], get_ints(parts[2]))

                    ops += 1
                elif a in locations:
                    locations[b] = vsub(locations[a], get_ints(parts[2]))

                    assert locations[a] == vadd(locations[b], get_ints(parts[2]))

                    ops += 1
                else:
                    next_data.append(line)

        print('did', ops, 'ops in pass')
        if data == next_data:

            data.sort(key=lambda x:x[2])

            for line in data:

                parts = line.split()

                if parts[2] == 'between':
                    a, b, c = parts[3], parts[0], parts[5]
                    a_in, b_in, c_in = a in locations, b in locations, c in locations
                    assert sum([a_in, b_in, c_in]) < 2
                    print('unsolved/between:', line, ';', a, b, c, a_in, b_in, c_in)
                    pass
                else:
                    a, b = parts[0], parts[4]
                    assert sum([a in locations, b in locations]) == 0

                    print('unsolved/offset:', line, ';', a, b, a in locations, b in locations)
                    pass
                print()

            break
        else:
            data = next_data

    print('\nsolved:', len(locations))
    # print('\n'.join(f'{k}: {v}' for k,v in locations.items()))

    print('\n\nunsolved:', len(data))
    # print('\n'.join(data))

    render_dict = {vidiv(k, (10, 10)): '#' for k in locations.values()}
    bounds = grid_bounds(render_dict)

    # render_dict = {vsub(k, (bounds[0], bounds[1])): v for k, v in render_dict.items()}
    # print(render_dict)
    # print(bounds)
    #
    # print_2d(' ', render_dict)

    # canvas = Image.new('RGB', (bounds[2]+1, bounds[3]+1), color='black')
    # for k,v in render_dict.items():
    #     canvas.putpixel(k, (255,255,255))
    #
    # canvas.save('d7.png')

    # fuck it

    solver = Solver()

    solver_points = {}
    for k, v in locations.items():
        print(k, v)
        x, y = (Int(f'{k}_x'), Int(f'{k}_y'))
        solver_points[k] = (x, y)

        solver.add(x == v[0])
        solver.add(y == v[1])

    print(solver_points)

    for line in data:
        parts = line.split()
        if parts[2] == 'between':  # JVBFD is between HK and WGSGDH
            a, b, c = parts[3], parts[0], parts[5]
            if a not in solver_points:
                solver_points[a] = (Int(f'{a}_x'), Int(f'{a}_y'))
            if b not in solver_points:
                solver_points[b] = (Int(f'{b}_x'), Int(f'{b}_y'))
            if c not in solver_points:
                solver_points[c] = (Int(f'{c}_x'), Int(f'{c}_y'))

            s_a = solver_points[a]
            s_b = solver_points[b]
            s_c = solver_points[c]

            solver.add(s_a[0] + s_c[0] == s_b[0] * 2)
            solver.add(s_a[1] + s_c[1] == s_b[1] * 2)

        else:                      # QHCN is -206,-74 from VVD
            a, b = parts[0], parts[4]

            if a not in solver_points:
                solver_points[a] = (Int(f'{a}_x'), Int(f'{a}_y'))
            if b not in solver_points:
                solver_points[b] = (Int(f'{b}_x'), Int(f'{b}_y'))

            s_a = solver_points[a]
            s_b = solver_points[b]

            # locations[a] = vadd(locations[b], get_ints(parts[2]))

            x_off, y_off = get_ints(parts[2])
            print(x_off, y_off)
            solver.add(s_a[0] == s_b[0] + x_off)
            solver.add(s_a[1] == s_b[1] + y_off)

        print(solver.check())

    for asrt in solver.assertions():
        print(asrt)


    model = solver.model()
    solution = model[solver_points['X'][0]].as_long(), model[solver_points['X'][1]].as_long()
    return ','.join(str(i) for i in solution)


    # return locations['X']


# def p2():
#     data = parse_lines()
#
#     solver = Solver()
#
#     solver_points = {}
#
#     for line in data:
#         parts = line.split()
#         a = parts[0]
#
#         if parts[2] == 'at':         # HQ is at 16286,14946
#             x, y = get_ints(parts[3])
#
#             if a not in solver_points:
#                 solver_points[a] = (Int(f'{a}_x'), Int(f'{a}_y'))
#
#             solver.add(solver_points[a][0] == x)
#             solver.add(solver_points[a][1] == y)
#         elif parts[2] == 'between':  # JVBFD is between HK and WGSGDH
#             b, c = parts[3], parts[5]
#
#             if a not in solver_points:
#                 solver_points[a] = (Int(f'{a}_x'), Int(f'{a}_y'))
#             if b not in solver_points:
#                 solver_points[b] = (Int(f'{b}_x'), Int(f'{b}_y'))
#             if c not in solver_points:
#                 solver_points[c] = (Int(f'{c}_x'), Int(f'{c}_y'))
#
#             solver.add(solver_points[a][0]*2 == solver_points[b][0] + solver_points[c][0])
#             solver.add(solver_points[a][1]*2 == solver_points[b][1] + solver_points[c][1])
#
#         else:                        # QHCN is -206,-74 from VVD
#             b = parts[-1]
#
#             if a not in solver_points:
#                 solver_points[a] = (Int(f'{a}_x'), Int(f'{a}_y'))
#             if b not in solver_points:
#                 solver_points[b] = (Int(f'{b}_x'), Int(f'{b}_y'))
#
#             x, y = get_ints(parts[2])
#
#             solver.add(solver_points[a][0] == solver_points[b][0] + x)
#             solver.add(solver_points[a][1] == solver_points[b][1] + y)
#
#         print(solver.check(), solver.assertions()[-2:], line)
#
#
#     for asrt in solver.assertions():
#         print(asrt)
#
#     model = solver.model()
#     solution = model[solver_points['X'][0]].as_long(), model[solver_points['X'][1]].as_long()
#     return ','.join(str(i) for i in solution)


# not 16857,16658


if __name__ == '__main__':
    setday(7)

    print('part1:', p1())
    print('part2:', p2())
