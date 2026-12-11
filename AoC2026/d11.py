from aoc import *


def parse():
    data = parse_lines()
    data = [[(int(s) if (s.isnumeric() or (s[0] == '-' and len(s) > 1)) else s) for s in line.split()] for line in data]

    for i in range(len(data)):
        if data[i][3] == '+':
            data[i][2:5] = reversed(data[i][2:5])
    return data


def p1():
    data = parse()

    acc = 2026
    for line in data:
        a, op = line[2:4]

        if len(line) > 5:
            cond_op, cond_val = line[7:]

            if (cond_op == '<' and acc >= cond_val) or (cond_op == '>' and acc <= cond_val):
                continue

        if op == '+':
            acc = a + acc
        else:
            acc = a - acc

    return acc


def inverse_transform(a, b, op, val):
    if op == '+':
        return a - val, b - val
    else:
        return val - b, val - a


def p2():
    data = parse()

    ranges = [(2026, 2026)]

    for line in reversed(data):
        new_ranges = []

        for r in ranges:
            val, op = line[2:4]

            if len(line) == 5:
                new_ranges.append(inverse_transform(*r, op, val))
            else:
                cond_op, cond_val = line[7:]

                if cond_op == '<':
                    true_inf = [(-INF, cond_val - 1)]
                    false_inf = [(cond_val, INF)]
                else:
                    true_inf = [(cond_val + 1, INF)]
                    false_inf = [(-INF, cond_val)]

                true_ranges = intersect_ranges([inverse_transform(*r, op, val)], true_inf)
                false_ranges = intersect_ranges([r], false_inf)

                new_ranges.extend(true_ranges)
                new_ranges.extend(false_ranges)

        ranges = merge_ranges(new_ranges)

    return sum(r[1] - r[0] + 1 for r in ranges)


if __name__ == '__main__':
    setday(11)

    print('part1:', p1())
    print('part2:', p2())
