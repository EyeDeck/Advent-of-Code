from aoc import *


def solve(start_pad=0):
    data = parse_lines()
    seed = data[0].split()[-1]
    p_start = int(data[1].split()[-1]) + start_pad
    p_len = int(data[2].split()[-1])

    pw = [c for c in seed]

    # figure out how much of the seed we actually need to generate
    sim_len = len(pw)
    i = 1
    while sim_len < p_start + p_len:
        sim_len += i
        i += 1
    real_len_req = i + i

    # actually generate that much seed
    i = 1
    while len(pw) < real_len_req:
        new_end = list(reversed(pw[i-1:i+i-1]))
        pw.extend(new_end)
        i += 1

    # now fake-ly continue until we're past the password
    sim_len = len(pw)
    while sim_len < p_start + p_len:
        sim_len += i
        i += 1

    # back off 2 steps (in case the actual password spans two steps like the example)
    i -= 1
    sim_len -= i
    i -= 1
    sim_len -= i

    # generate what would be appended to the seed for the last 2 steps
    search_list = list(reversed(pw[i-1:i+i-1]))
    i += 1
    search_list.extend(list(reversed(pw[i-1:i+i-1])))

    # figure out the exact indices we have to slice out of the seed end
    start_point = p_start - sim_len - 1
    end_point = p_start - sim_len + p_len - 1

    return ''.join(search_list[start_point:end_point])


if __name__ == '__main__':
    setday(8)

    print('part1:', solve())
    print('part2:', solve(100000000000000))
