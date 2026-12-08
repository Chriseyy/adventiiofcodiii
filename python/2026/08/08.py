

with open('2026/inputs/08/input.txt') as f:
# with open('2026/inputs/08/dummy_input.txt') as f:
    txt = f.read().split()

print(txt)



def part1(txt):
    seed = txt[1]
    password_start = int(txt[4])
    password_lenght = int(txt[-1])
    len_seed = len(seed)

    step = 1
    while len_seed < password_start+password_lenght:
        if step == 1:
            seed += seed[0]
        else:
            seed += seed[step-1:step-1+step][::-1]
        step += 1
        len_seed = len(seed)

    return seed[password_start-1:password_start-1+password_lenght]
    

print(f"Part 1: {part1(txt)}")


def part2(txt):
    seed = txt[1]
    extra_start = 100000000000000
    password_start = int(txt[4]) + extra_start
    password_lenght = int(txt[-1])
    len_seed = len(seed)

    result = ""
    for i in range(password_lenght):
        search_pos = password_start + i

        while search_pos > len_seed:
            d = search_pos - len_seed


            n = int((2 * d) ** 0.5)
            while n * (n + 1) // 2 < d:
                n += 1
            while (n - 1) * n // 2 >= d:
                n -= 1

            prev_len = len_seed + (n - 1) * n // 2
            offset = search_pos - prev_len
            search_pos = 2 * n - offset

        result += seed[search_pos - 1]

    return result

print(f"Part 2: {part2(txt)}")


