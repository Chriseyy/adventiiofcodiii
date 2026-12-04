

with open('2026/inputs/04/input.txt') as f:
# with open('2026/inputs/03/dummy_input4.txt') as f:
    txt = f.read().split()

# print(txt)


# def distance_check(barcode):
#     known = []
#     for pos, zeichen in enumerate(barcode):
#         if zeichen != '?':
#             known.append((pos, zeichen))

#     forbidden_distance = set()
#     for i in range(len(known)):
#         for j in range(i + 1, len(known)):
#             pos1, color1 = known[i]
#             pos2, color2 = known[j]
        
#             if color1 != color2:
#                 forbidden_distance.add(pos2 - pos1)

#     k = 1
#     while True:
#         if all(distance % k != 0 for distance in forbidden_distance):
#             return k
#         k += 1


def distance_check(barcode):
    for k in range(1, len(barcode) + 1):
        
        pattern = [None] * k  
        valid = True
        
        for pos, color in enumerate(barcode):
            if color == '?':
                continue     
                
            postion = pos % k 
            
            if pattern[postion] is None:
                pattern[postion] = color     
            elif pattern[postion] != color:
                valid = False             
                break                     
        
        if valid:
            return k          


def part1(txt):
    sum_all = 0
    for b in txt:
        result = distance_check(b)
        sum_all += result

    return sum_all
print(f"Part 1: {part1(txt)}")


def part2(txt):
    txt_long = ''.join(txt)
    # print(txt_long)

    sum_all = 0
    result = distance_check(txt_long)
    sum_all += result

    return sum_all
print(f"Part 2: {part2(txt)}")

