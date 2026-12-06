

with open('2026/inputs/06/input.txt') as f:
# with open('2026/inputs/06/dummy_input.txt') as f:
    txt = f.read().split()

# print(txt)


# def build_neighbor_dict(txt):
#     neighbor_dict = {}
#     for i in txt:
#         # print(i)
#         node = i.split("-")[0]
#         neighbor = i.split("-")[1].split(",")
#         if node not in neighbor_dict:
#             neighbor_dict[node] = []
#             for y in neighbor:
#                 neighbor_dict[node].append(y)
#                 if y not in neighbor_dict:
#                     neighbor_dict[y] = [node]
#                 else:
#                     neighbor_dict[y].append(node)
#         else:       
#             for y in neighbor:
#                 neighbor_dict[node].append(y)
#                 if y not in neighbor_dict:
#                     neighbor_dict[y] = [node]
#                 else:
#                     neighbor_dict[y].append(node)

#     return neighbor_dict

def build_neighbor_dict(txt):
    neighbor_dict = {}
    for line in txt:
        node, rest = line.split("-")
        for y in rest.split(","):
            neighbor_dict.setdefault(node, set()).add(y)
            neighbor_dict.setdefault(y, set()).add(node)
    return neighbor_dict


def part1(txt):
    neighbor_dict = build_neighbor_dict(txt)
    # print(neighbor_dict)

    while len(neighbor_dict) > 1:
        rand = {node for node, neighbors in neighbor_dict.items() if len(neighbors) < 4}

        for node in rand:
            del neighbor_dict[node]

        for node in neighbor_dict:
            neighbor_dict[node] = [n for n in neighbor_dict[node] if n not in rand]

    result = next(iter(neighbor_dict.keys()))  #list(neighbor_dict.keys())[0]
    return result

print(f"Part 1: {part1(txt)}")


def part1_bfs(txt):
    neighbor_dict = build_neighbor_dict(txt)

    layer = {node for node, neighbors in neighbor_dict.items() if len(neighbors) < 4}
    visited = set(layer)

    while layer:
        next_layer = set()
        for node in layer:
            for neighbor in neighbor_dict[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    next_layer.add(neighbor)

        if not next_layer:
            return next(iter(layer))

        layer = next_layer

print(f"Part 1 BFS: {part1_bfs(txt)}")



def build_grid_please(neighbor_dict):
    corner = None
    for node, neighbors in neighbor_dict.items():
        if len(neighbors) == 2:
            corner = node
            break

    first_neighbor = None
    for neighbor in neighbor_dict[corner]:
        first_neighbor = neighbor
        break

    first_row = [corner, first_neighbor]

    while len(neighbor_dict[first_row[-1]]) == 3:
        current_node = first_row[-1]
        previous_node = first_row[-2]

        for neighbor in neighbor_dict[current_node]:
            if neighbor != previous_node and len(neighbor_dict[neighbor]) < 4:
                first_row.append(neighbor)
                break

    grid = [first_row]
    used_nodes = set(first_row)

    while len(used_nodes) < len(neighbor_dict):
        previous_row = grid[-1]
        next_row = []

        for node in previous_row:
            for neighbor in neighbor_dict[node]:
                if neighbor not in used_nodes:
                    next_row.append(neighbor)
                    break

        grid.append(next_row)
        used_nodes.update(next_row)

    positions = {}
    for row_index, row in enumerate(grid):
        for col_index, node in enumerate(row):
            positions[node] = (col_index, row_index)

    return positions


def part2(txt):
    neighbor_dict = build_neighbor_dict(txt)
    pos = build_grid_please(neighbor_dict)

    # # dummy
    # targets = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    # wanted = "7"

    #haupt 
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    wanted = "2026"

    transforms = [
        lambda x, y: ( x,  y),   # 0
        lambda x, y: (-y,  x),   # 90 gedreht
        lambda x, y: (-x, -y),   # 180 gedreht
        lambda x, y: ( y, -x),   # 270 gedreht
        lambda x, y: (-x,  y),   # gespiegelt + 0
        lambda x, y: ( y,  x),   # gespiegelt + 90 (x und y getauscht)
        lambda x, y: ( x, -y),   # gespiegelt + 180
        lambda x, y: (-y, -x),   # gespiegelt + 270
    ]

    for t in transforms:
        x, y = pos["1"]   
        x1, y1 = t(x, y)   # x2, y2 = t(*pos["1"])
        dx = targets["1"][0] - x1
        dy = targets["1"][1] - y1

        x, y = pos["2"]
        x2, y2 = t(x, y)   # x3, y3 = t(*pos["2"])

        x, y = pos["3"]
        x3, y3 = t(x, y)   # x3, y3 = t(*pos["3"])

        if (x2 + dx, y2 + dy) == targets["2"] and (x3 + dx, y3 + dy) == targets["3"]:
            x, y = pos[wanted]
            wx, wy = t(x, y)   # wx, wy = t(*pos[wanted])
            return f"{wx + dx},{wy + dy}"


print(f"Part 2: {part2(txt)}")
