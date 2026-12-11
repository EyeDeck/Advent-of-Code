from aoc import *

# from z3 import *

def p1():
    data = parse_lines()
    data = [[(int(s) if (s.isnumeric() or (s[0] == '-' and len(s) > 1)) else s) for s in line.split()] for line in data]

    acc = 2026
    for sp in data:
        a, op, b = sp[2:5]

        print(sp)

        if len(sp) > 5:
            cond_op = operator.lt if sp[-2] == '<' else operator.gt
            cond_val = sp[-1]

            if not cond_op(acc, cond_val):
                continue

        func = operator.add if op == '+' else operator.sub
        acc = func((acc if a == 'acc' else a), (acc if b == 'acc' else b))

    return acc


def p2():
    data = parse_lines()

    data = [[(int(s) if (s.isnumeric() or (s[0] == '-' and len(s) > 1)) else s) for s in line.split()] for line in data]

    o = Optimize()

    print(data)

    acc_0 = Int('acc0')
    acc_last = acc_0

    for i, sp in enumerate(data):

        a, op, b = sp[2:5]

        acc_x = Int(f'acc{i+1}')

        if len(sp) > 5:
            cond_op = sp[-2]
            cond_val = sp[-1]
            if cond_op == '>':
                if op == '+':
                    o.add(If(acc_last > cond_val, acc_x == acc_last + b, acc_x == acc_last))
                else:
                    o.add(If(acc_last > cond_val, acc_x == a - acc_last, acc_x == acc_last))
            else:
                if op == '+':
                    o.add(If(acc_last < cond_val, acc_x == acc_last + b, acc_x == acc_last))
                else:
                    o.add(If(acc_last < cond_val, acc_x == a - acc_last, acc_x == acc_last))
        else:
            if op == '+':
                o.add(acc_x == acc_last + b)
            else:
                o.add(acc_x == a - acc_last)

        acc_last = acc_x


    ct = 0

    for asst in o.assertions():
        print(asst)

    ranges = []

    while True:
        o.push()

        o.add(acc_last == 2026)

        v = o.minimize(acc_0)

        if o.check() != sat:
            break

        lower_bound = v.value().as_long()

        o.pop()


        o.push()

        o.add(acc_0 >= lower_bound)
        o.add(acc_last != 2026)

        v = o.minimize(acc_0)

        if o.check() != sat:
            break

        upper_bound = v.value().as_long()

        o.pop()
        o.pop()

        extra = (upper_bound) - lower_bound

        print('found range', lower_bound, 'to', upper_bound, extra)

        o.add(acc_0 > upper_bound)

        print(o.assertions()[-5:])

        ct += extra

    return ct


def inverse_transform(ranges, op, value):
    if op == '+':
        return [(a - value, b - value) for a, b in ranges]
    else:
        return [(value - b, value - a) for a, b in ranges]


def p2():
    data = parse_lines()
    data = [[(int(s) if (s.isnumeric() or (s[0] == '-' and len(s) > 1)) else s) for s in line.split()] for line in data]

    for i in range(len(data)):
        if data[i][3] == '+':
            data[i][2:5] = reversed(data[i][2:5])


    ranges = [(2026, 2026)]

    for line in reversed(data):
        print(line)
        new_ranges = []
        for r in ranges:
            op = line[3]
            line_v = line[2]
            # op_func = vsub if op == '+' else vadd

            if len(line) == 5:
                new_ranges.extend(inverse_transform([r], op, line_v))
            else:
                cond_op = line[-2]
                cond_val = line[-1]

                if cond_op == '<':
                    true_inf = [(-INF, cond_val - 1)]
                    false_inf = [(cond_val, INF)]
                else:
                    true_inf = [(cond_val + 1, INF)]
                    false_inf = [(-INF, cond_val)]

                true_ranges = intersect_ranges(inverse_transform([r], op, line_v), true_inf)
                false_ranges = intersect_ranges([r], false_inf)

                new_ranges.extend(true_ranges)
                new_ranges.extend(false_ranges)

                # print(new_ranges)

        new_ranges = merge_ranges(new_ranges)
        ranges = new_ranges
        # print(ranges)
        # input()
    print('range ct', len(ranges))

    acc = 0
    for r in ranges:
        acc += r[1] - r[0] + 1

    return acc



if __name__ == '__main__':
    setday(11)

    print('part1:', p1())
    print('part2:', p2())
