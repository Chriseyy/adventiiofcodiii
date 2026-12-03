

with open('2026/inputs/03/input.txt') as f:
# with open('2026/inputs/03/dummy_input4.txt') as f:
    txt = f.read().split()

# print(txt)


def check_if_cube(char_in_line, txt, line_idx):
    if char_in_line == []:
        return 0

    cubes_found = 0
    for i in range(len(char_in_line)-1):
        for j in range(i+1, len(char_in_line)):
            distance = char_in_line[j] - char_in_line[i]
            if (line_idx + distance < len(txt)
                    and txt[line_idx + distance][char_in_line[i]] == "#"
                    and txt[line_idx + distance][char_in_line[j]] == "#"):
                cubes_found += 1
    return cubes_found  


def part1(txt):
    cubes_found = 0
    for line_idx in range(len(txt)-1):
        char_in_line = [char_idx for char_idx, ch in enumerate(txt[line_idx]) if ch == "#"]
        cubes_found += check_if_cube(char_in_line, txt, line_idx)
            
    return cubes_found


print(f"Part 1: {part1(txt)}")



def part2(txt):
    trees = set()
    for row_idx, line in enumerate(txt):
        for char_idx, ch in enumerate(line):
            if ch == "#":
                trees.add((row_idx,char_idx))


    cubes_found = 0
    for row1, char1 in trees:
        for row2, char2 in trees:
            if (row1, char1) == (row2, char2):
                continue

            distance_row = row2 - row1
            distance_char = char2 - char1

            if ((row1 - distance_char, char1 + distance_row) in trees
                    and (row2 - distance_char, char2 + distance_row) in trees):
                cubes_found += 1

    return cubes_found // 4

print(f"Part 2: {part2(txt)}")

