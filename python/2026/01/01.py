

# txt = open('2025/inputs/01/input_test.txt').read().split()
txt = open('2026/inputs/01/input.txt').read().split()
# with open('2026/inputs/01/input.txt') as f:
#     txt = f.read().split()

# print(txt)

def part1(txt):
    count_dict = {}
    for i in range(len(txt)):
        if txt[i] not in count_dict:
            count_dict[txt[i]] = 1
        else:
            count_dict[txt[i]] += 1

    count_dict = dict(sorted(count_dict.items(), key=lambda item: item[1], reverse=True))
    count_dict_keys = list(map(int, count_dict.keys()))

    result = count_dict_keys[0] * count_dict_keys[1] * count_dict_keys[2]
    return result

def part2(txt):
    count_dict = {}
    for i in range(len(txt)):
        if txt[i] not in count_dict:
            count_dict[txt[i]] = 1
        else:
            count_dict[txt[i]] += 1

    count_dict = dict(sorted(count_dict.items(), key=lambda item: item[1]))
    count_dict_keys = list(map(int, count_dict.keys()))

    result = count_dict_keys[0] * count_dict_keys[1] * count_dict_keys[2]
    return result

print(f"Part 1: {part1(txt)}")
print(f"Part 2: {part2(txt)}")


#  better solution
def solve(txt):
    counts = {}
    for item in txt:
        counts[item] = counts.get(item, 0) + 1

    sorted_ids = sorted(counts, key=counts.get)

    p1 = int(sorted_ids[-1]) * int(sorted_ids[-2]) * int(sorted_ids[-3])
    p2 = int(sorted_ids[0]) * int(sorted_ids[1]) * int(sorted_ids[2])

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")
    return p1, p2

solve(txt)