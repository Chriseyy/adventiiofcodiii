

with open('2026/inputs/09/input.txt') as f:
# with open('2026/inputs/09/dummy_input.txt') as f:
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

    return total, txt

p1_result, board_after_p1 = part1(txt)
print(f"Part 1: {p1_result}")

### part 2 

SYMBOLS = {
    "|": ("up", "down"),
    "-": ("left", "right"),
    "F": ("down", "right"),
    "7": ("down", "left"),
    "L": ("up", "right"),
    "J": ("up", "left"),
}

MOVES = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}


def rules2(txt, line_idx, char_idx):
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

    if len(must_connect) > 2 or len(can_connect) < 2:
        return []

    possible = []
    for sym, dirs in SYMBOLS.items():
        if all(m in dirs for m in must_connect) and all(d in can_connect for d in dirs):
            possible.append(sym)

    return possible


def has_small_loop(txt, total_traces):
    visited = set()
    line_count = len(txt)
    col_count = len(txt[0])

    for line_idx in range(line_count):
        for char_idx in range(col_count):
            curr_field = txt[line_idx][char_idx]
            if curr_field not in SYMBOLS or (line_idx, char_idx) in visited:
                continue

            stack = [(line_idx, char_idx)]
            component = set()
            touches_dot = False

            while stack:
                r, c = stack.pop()
                if (r, c) in component:
                    continue
                component.add((r, c))
                visited.add((r, c))

                for d_name in SYMBOLS[txt[r][c]]:
                    dr, dc = MOVES[d_name]
                    nr, nc = r + dr, c + dc
                    if txt[nr][nc] == ".":
                        touches_dot = True
                    elif (nr, nc) not in component:
                        stack.append((nr, nc))

            if not touches_dot and len(component) < total_traces:
                return True

    return False


def propagate(txt):
    changed = True
    while changed:
        changed = False
        for line_idx in range(len(txt)):
            for char_idx in range(len(txt[line_idx])):
                if txt[line_idx][char_idx] == ".":
                    options = rules2(txt, line_idx, char_idx)
                    if len(options) == 0:
                        return False
                    if len(options) == 1:
                        txt[line_idx][char_idx] = options[0]
                        changed = True
    return True


def solve(txt, total_traces):
    if not propagate(txt):
        return None

    if has_small_loop(txt, total_traces):
        return None

    best_pos = None
    best_options = None
    for line_idx in range(len(txt)):
        for char_idx in range(len(txt[line_idx])):
            if txt[line_idx][char_idx] == ".":
                options = rules2(txt, line_idx, char_idx)
                if best_options is None or len(options) < len(best_options):
                    best_pos = (line_idx, char_idx)
                    best_options = options

    if best_pos is None:
        return txt

    line_idx, char_idx = best_pos
    for sym in best_options:
        new_txt = [row[:] for row in txt]
        new_txt[line_idx][char_idx] = sym
        result = solve(new_txt, total_traces)
        if result is not None:
            return result

    return None


def part2(board):
    total_traces = sum(
        1
        for line in board
        for char in line
        if char != "#"
    )
    # for i in board:
    #     print(i)
    # print(total_traces)

    solved = solve(board, total_traces)

    if solved is None:
        return "Keine Lösung gefunden"

    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for line_idx in range(len(solved)):
        for char_idx in range(len(solved[line_idx])):
            curr_field = solved[line_idx][char_idx]
            if curr_field in times:
                pos_factor = 1 + line_idx + 1000 * char_idx
                total += times[curr_field] * pos_factor

    return total


print(f"Part 2: {part2(board_after_p1)}")