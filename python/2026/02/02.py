

with open('2026/inputs/02/input.txt') as f:
    txt = f.read().split()[0]


print(txt)
# txt = "obbvb"
# txt = "roygbv"
# txt = "vbgyor"
# txt = "vvvvvv"


def part1(txt):
    board = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    board_max = len(board)
    step_count = 0

    board_idx = 1
    prog_idx = 0
    while prog_idx < len(txt):
        step_count += 1
        if txt[prog_idx] == board[board_idx]:
            prog_idx += 1
        
        board_idx += 1
        
        if board_idx >= board_max:
                board_idx = 0

    return step_count

print(f"Part 1: {part1(txt)}")



# txt = "rybryb"
# rearranged_txt = "rrbbyy"

# txt = "vrvbvg"
# rearranged_txt = "rvvvbg"

# txt = "groovyyoyo"
# txt = "roygbvroygbvroygbv"

def part2(txt):
    board = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    best_order = "rvbgyo"
    txt = "".join(sorted(txt, key=best_order.index))  # sorted
    board_max = len(board)
    step_count = 0

    board_idx = 1
    prog_idx = 0
    while prog_idx < len(txt):
        step_count += 1
        if txt[prog_idx] == board[board_idx]:
            prog_idx += 1
        
        board_idx += 1
        
        if board_idx >= board_max:
                board_idx = 0

    return step_count

print(f"Part 2: {part2(txt)}")
