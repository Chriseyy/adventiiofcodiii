

# with open('2026/inputs/09/input.txt') as f:
with open('2026/inputs/09/dummy_input.txt') as f:
    txt = f.read().split("\n")

# print(txt)

def rules(txt, line_idx, char_idx):
    line_count = len(txt)
    col_count = len(txt[0])
    directions = [
        (-1, 0, "up"),
        (1, 0, "down"),
        (0, -1, "left"),
        (0, 1, "right"),
    ]

    must_connect = [] 
    can_connect = [] 

    for d_line, d_char, name in directions:
        new_line = line_idx + d_line
        new_char = char_idx + d_char

        if 0 <= new_line < line_count and 0 <= new_char < col_count:
            symbol = txt[new_line][new_char]

            if symbol == ".":
                can_connect.append(name)
            elif name == "up" and symbol in "|F7":
                must_connect.append(name)
                can_connect.append(name)
            elif name == "down" and symbol in "|LJ":
                must_connect.append(name)
                can_connect.append(name)
            elif name == "left" and symbol in "-FL":
                must_connect.append(name)
                can_connect.append(name)
            elif name == "right" and symbol in "-7J":
                must_connect.append(name)
                can_connect.append(name)

    if len(must_connect) == 2:
        chosen = must_connect
    elif len(can_connect) == 2:
        chosen = can_connect
    else:
        return "." 

    if "up" in chosen and "down" in chosen:
        return "|"
    if "left" in chosen and "right" in chosen:
        return "-"
    if "down" in chosen and "right" in chosen:
        return "F"
    if "down" in chosen and "left" in chosen:
        return "7"
    if "up" in chosen and "right" in chosen:
        return "L"
    if "up" in chosen and "left" in chosen:
        return "J"


def part1(txt):
    txt = [list(line) for line in txt]

    changed = True
    while changed:
        changed = False
        for line_idx in range(len(txt)):
            for char_idx in range(len(txt[line_idx])):
                curr_field = txt[line_idx][char_idx]
                if curr_field == ".":
                    new_symbol = rules(txt, line_idx, char_idx)
                    if new_symbol != ".":
                        txt[line_idx][char_idx] = new_symbol
                        changed = True

    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for line_idx in range(len(txt)):
        for char_idx in range(len(txt[line_idx])):
            curr_field = txt[line_idx][char_idx]
            if curr_field in times:
                pos_factor = 1 + line_idx + 1000 * char_idx
                total += times[curr_field] * pos_factor

    return total

print(f"Part 1: {part1(txt)}")

def part2(txt):
    txt = [list(line) for line in txt]

    changed = True
    while changed:
        changed = False
        for line_idx in range(len(txt)):
            for char_idx in range(len(txt[line_idx])):
                curr_field = txt[line_idx][char_idx]
                if curr_field == ".":
                    new_symbol = rules(txt, line_idx, char_idx)
                    if new_symbol != ".":
                        txt[line_idx][char_idx] = new_symbol
                        changed = True
    for i in txt:
        print(i)

print(f"Part 2: {part2(txt)}")

