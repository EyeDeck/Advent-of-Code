from aoc import *


def p1():
    acc = 0
    data = parse_lines()
    seed = data[0].split()[-1]
    p_start = int(data[1].split()[-1])
    p_len = int(data[2].split()[-1])

    pw = [c for c in seed]

    i = 1
    while True:

        pw.extend(reversed(pw[i-1:i+i-1]))

        i += 1

        if len(pw) > p_start+p_len:
            return ''.join(pw[p_start-1:p_start+p_len-1])



def p2():
    acc = 0
    data = parse_lines()
    seed = data[0].split()[-1]
    p_start = int(data[1].split()[-1]) + 100000000000000
    # p_start = int(data[1].split()[-1])
    p_len = int(data[2].split()[-1])

    pw = [c for c in seed]

    stop_point = 21_000_000
    # stop_point = 22
    # stop_point = 300

    i = 1
    while len(pw) < stop_point:
        new_end = list(reversed(pw[i-1:i+i-1]))
        pw.extend(new_end)
        i += 1

        if i % 100 == 0:
            print(len(pw), i-1, i+i-1)
    # print('stopped after building string to:\n', ''.join(pw))
    print('built string to step', i, 'with len', len(pw))
    # print('stopped after building string to:\n')

    sim_len = len(pw)
    while sim_len < p_start + p_len:
        i += 1
        sim_len += i - 1

        # print(i, sim_len, sim_len / 100000000000000)
        # print(len(pw), i-1, i+i-1)
        # input(f'{len(pw)}, {i-1}, {i+i-1}')

    print('simulated to step', i, 'with sim len', sim_len)

    sim_len -= i - 1
    i -= 1

    sim_len -= i - 1
    i -= 1

    print('backed off twice to step', i, 'with sim len', sim_len)

    print(sim_len, ';', i)

    start_point = p_start - sim_len - 1
    end_point = p_start - sim_len + p_len - 1

    print('calculated slice:', start_point, end_point)

    search_list = list(reversed(pw[i-1:i+i-1]))
    i += 1
    search_list.extend(list(reversed(pw[i-1:i+i-1])))
    i += 1
    search_list.extend(list(reversed(pw[i-1:i+i-1])))

    print('search_list len', len(search_list), 'w/ sim', sim_len+len(search_list))
    # new_end = list(reversed(pw[i-1:i+i-1]))
    # print(new_end)

    # print(''.join(pw))
    # print(''.join(search_list))

    return ''.join(search_list[start_point:end_point])


def p2():
    acc = 0
    data = parse_lines()
    seed = data[0].split()[-1]
    p_start = int(data[1].split()[-1]) + 100000000000000
    p_len = int(data[2].split()[-1])

    pw = [c for c in seed]

    sim_len = len(pw)
    i = 0
    while sim_len < p_start + p_len:
        i += 1
        sim_len += i

        # print('Step', i, 'len', sim_len, '; next chunk start/end:', i-1, i+i-1)

    real_len_req = i+i-1

    i = 1
    while len(pw) < real_len_req:
        new_end = list(reversed(pw[i-1:i+i-1]))
        pw.extend(new_end)
        i += 1

    # print('built string:', ''.join(pw))

    sim_len = len(pw)
    while sim_len < p_start + p_len:
        i += 1
        sim_len += i - 1

        # print(i, sim_len, sim_len / 100000000000000)
        # print(len(pw), i-1, i+i-1)
        # input(f'{len(pw)}, {i-1}, {i+i-1}')

    print('simulated to step', i, 'with sim len', sim_len)

    sim_len -= i - 1
    i -= 1

    sim_len -= i - 1
    i -= 1

    skip_len = sim_len - len(pw)

    start_point = p_start - sim_len - 1
    end_point = p_start - sim_len + p_len - 1

    print('calculated slice:', start_point, end_point)

    search_list = list(reversed(pw[i-1:i+i-1]))
    i += 1
    search_list.extend(list(reversed(pw[i-1:i+i-1])))

    # print(f"{''.join(pw)}{skip_len*' '}{''.join(search_list)}")

    return ''.join(search_list[start_point:end_point])




if __name__ == '__main__':
    setday(8)

    print('part1:', p1())
    print('part2:', p2())
