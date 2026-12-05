

with open('2026/inputs/05/input.txt') as f:
# with open('2026/inputs/05/dummy_input.txt') as f:
    txt = f.read().split()

# print(txt)

def rules(button, value):
    btn = button[1:-1]  

    if btn == "do_nothing":
        return value

    elif btn == "bksp":
        s = str(value)
        return 0 if len(s) <= 1 else int(s[:-1])

    elif btn == "oct":
        return int(oct(value)[2:])

    elif "->" in btn:
        old_val, new_val = btn.split("->")
        return int(str(value).replace(old_val, new_val))

    elif btn.startswith("/"):
        divisor = int(btn[1:])
        return value // divisor  

    elif btn.startswith("*"):
        multiplier = int(btn[1:])
        return value * multiplier

    else:
        if value == 0:
            return int(btn)
        return int(str(value) + btn)


def part1(txt):
    input_buttons = txt.copy()
    input_buttons.append("[do_nothing]")
    
    combos = [[a, b, c] for a in input_buttons for b in input_buttons for c in input_buttons]
    reachable = set()

    for combo in combos:
        val = 0
        for button in combo:
            val = rules(button, val)
        reachable.add(val)

    return sum(reachable)

print(f"Part 1: {part1(txt)}")


def part1_bfs(txt):
    visited = {0}
    current_layer = {0}

    for _ in range(3):
        next_layer = set()
        for val in current_layer:
            for button in txt:
                new_val = rules(button, val)
                if new_val not in visited:
                    visited.add(new_val)
                    next_layer.add(new_val)
        current_layer = next_layer

    return sum(visited)
print(f"Part 1 bfs: {part1_bfs(txt)}")

# dfs
def part2(txt):
    visited_values = {0}   
    todo_values = [0]      

    while todo_values:
        current = todo_values.pop()
        for button in txt:
            new_val = rules(button, current)
            if new_val <= 9999 and new_val not in visited_values:
                visited_values.add(new_val)
                todo_values.append(new_val)

    return sum(visited_values)
print(f"Part 2: {part2(txt)}")
