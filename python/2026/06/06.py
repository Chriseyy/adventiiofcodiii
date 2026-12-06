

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



def part2(txt):
    pass
print(f"Part 2: {part2(txt)}")
