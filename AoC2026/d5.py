from itertools import product

from aoc import *


# def val(n, v):
#     return n + v
#
# def mul(n, v):
#     return str(int(n) * v)
#
# def div(n, v):
#     return str(int(n) // v)
#
# def oct_(n):
#     return str(int(oct(int('173'))[2:]))


def p1():
    # acc = 0
    # data = parse_lines()[0].split()
    #
    # print(data)
    #
    # def octx(s):
    #     return int(str(oct(int(s))))
    #
    # for button in data:
    #     button = button.strip('[]')
    #     if button == 'oct':
    #         ops.append(oct)

    buttons = [
        lambda x: x.replace('0', '9'),
        lambda x: x + '5',
        lambda x: x.replace('1', '9'),
        lambda x: str(int(oct(int(x))[2:])),
        lambda x: str(int(x)*7),
        lambda x: x[:-1],
        lambda x: x + '7',
        lambda x: str(int(x)*9),
        lambda x: str(int(x)//3),
    ]

    seen = set()
    for i, op1 in enumerate(buttons):
        try:
            seen.add(int(op1('0')))
        except ValueError:
            pass
        for j, op2 in enumerate(buttons):
            try:
                seen.add(int(op2(op1('0'))))
            except ValueError:
                pass
            for k, op3 in enumerate(buttons):
                try:
                    seen.add(int(op3(op2(op1('0')))))
                except ValueError:
                    pass


    return sum(seen)



def p2():
    buttons = [
        lambda x: x.replace('0', '9'),
        lambda x: x + '5',
        lambda x: x.replace('1', '9'),
        lambda x: str(int(oct(int(x))[2:])),
        lambda x: str(int(x)*7),
        lambda x: x[:-1],
        lambda x: x + '7',
        lambda x: str(int(x)*9),
        lambda x: str(int(x)//3),
    ]

    seen = set()

    sys.setrecursionlimit(10000)

    @memo
    def do_op(v):
        for button in buttons:
            try:
                new_v = button(v)
            except ValueError:
                continue

            if len(new_v) > 4:
                continue

            if new_v in seen:
                continue

            print(v, new_v)
            seen.add(new_v)

            do_op(new_v)

    do_op('0')


    return sum(seen)


def p2():
    buttons = [
        lambda x: x.replace('0', '9'),
        lambda x: '5' if x == '0' else x + '5',
        lambda x: x.replace('1', '9'),
        lambda x: str(int(oct(int(x))[2:])),
        lambda x: str(int(x)*7),
        lambda x: x[:-1] if len(x) > 1 else '0',
        lambda x: '7' if x == '0' else x + '7',
        lambda x: str(int(x)*9),
        lambda x: str(int(x)//3),
    ]

    def find_ops(v):
        neighbors = []
        for button in buttons:
            try:
                new_v = button(v)
            except ValueError:
                continue

            if len(new_v) > 4:
                continue

            if new_v == '':
                continue

            neighbors.append(new_v)
        print('neighbors of', v, '=', neighbors)
        return neighbors

    stack = set('0')

    seen = set()
    while stack:
        v = stack.pop()
        print(v, stack)

        neighbors = find_ops(v)

        for neighbor in neighbors:
            if neighbor in seen:
                continue
            stack.add(neighbor)
            seen.add(neighbor)

    return sum(int(s) for s in seen)


if __name__ == '__main__':
    setday(5)

    print('part1:', p1())
    print('part2:', p2())
