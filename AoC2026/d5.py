from aoc import *


def parse_buttons():
    ops = []

    for raw in parse_lines()[0].split():
        raw = raw.strip('[]')
        if '->' in raw:
            a, b = raw.split('->')
            ops.append(lambda x, a=a, b=b: x.replace(a, b))
        elif '*' in raw:
            a = raw.strip('*')
            ops.append(lambda x, a=a: str(int(x) * int(a)))
        elif '/' in raw:
            a = raw.strip('/')
            ops.append(lambda x, a=a: str(int(x) // int(a)))
        elif raw == 'oct':
            ops.append(lambda x: str(int(oct(int(x))[2:])))
        elif raw == 'bksp':
            ops.append(lambda x: x[:-1] if len(x) > 1 else '0')
        else:
            a = raw
            ops.append(lambda x, a=a: a if x == '0' else x + a)

    return ops


def p1():
    buttons = parse_buttons()

    seen = set()
    for op1 in buttons:
        seen.add(int(op1('0')))

        for op2 in buttons:
            seen.add(int(op1(op2('0'))))

            for op3 in buttons:
                seen.add(int(op1(op2(op3('0')))))

    return sum(seen)


def p2():
    buttons = parse_buttons()

    seen = set()

    stack = set('0')
    while stack:
        v = stack.pop()

        for neighbor in [x for button in buttons if len(x := button(v)) <= 4]:
            if neighbor in seen:
                continue

            stack.add(neighbor)
            seen.add(neighbor)

    return sum(int(s) for s in seen)


if __name__ == '__main__':
    setday(5)

    print('part1:', p1())
    print('part2:', p2())
