
# txt = open('2025/inputs/12/input_test.txt').read()
txt = open('2025/inputs/12/input.txt').read()


def parse_input(input_text):
    lines = input_text.strip().split('\n')
    shapes = {}
    regions = []
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        
        if ':' in line and 'x' not in line:
            idx = int(line.split(':')[0])
            shape_lines = []
            i += 1
            while i < len(lines) and lines[i].strip() and ':' not in lines[i]:
                shape_lines.append(lines[i])
                i += 1
            shapes[idx] = shape_lines
        elif 'x' in line:
            parts = line.split(':')
            dims = parts[0].strip().split('x')
            width, height = int(dims[0]), int(dims[1])
            counts = list(map(int, parts[1].strip().split()))
            regions.append((width, height, counts))
            i += 1
        else:
            i += 1
    
    return shapes, regions

def get_shape_coords(shape_lines):
    coords = []
    for r, line in enumerate(shape_lines):
        for c, char in enumerate(line):
            if char == '#':
                coords.append((r, c))
    return coords

def normalize_coords(coords):
    if not coords:
        return []
    min_r = min(r for r, c in coords)
    min_c = min(c for r, c in coords)
    return tuple(sorted([(r - min_r, c - min_c) for r, c in coords]))

def rotate_90(coords):
    return normalize_coords([(-c, r) for r, c in coords])

def flip_hori(coords):
    return normalize_coords([(r, -c) for r, c in coords])

def get_all_ori(coords):
    orientations = set()
    current = normalize_coords(coords)
    
    for _ in range(4):
        orientations.add(current)
        flipped = flip_hori(list(current))
        orientations.add(flipped)
        current = rotate_90(list(current))
    
    return list(orientations)

def get_bounding_box(coords):
    max_r = max(r for r, c in coords)
    max_c = max(c for r, c in coords)
    return max_r + 1, max_c + 1

def can_place_fast(occupied, coords, row, col, width, height):
    for r, c in coords:
        pos = (row + r) * width + (col + c)
        if row + r >= height or col + c >= width or pos in occupied:
            return False
    return True

def place_fast(occupied, coords, row, col, width):
    positions = []
    for r, c in coords:
        pos = (row + r) * width + (col + c)
        occupied.add(pos)
        positions.append(pos)
    return positions

def remove_fast(occupied, positions):
    for pos in positions:
        occupied.discard(pos)

def solve_optimized(occupied, presents, width, height, idx=0, start_pos=0):
    if idx == len(presents):
        return True
    
    orientations = presents[idx]
    
    while start_pos < width * height and start_pos in occupied:
        start_pos += 1
    
    if start_pos >= width * height:
        return False
    
    start_row = start_pos // width
    start_col = start_pos % width
    
    for r in range(start_row, height):
        col_start = start_col if r == start_row else 0
        for c in range(col_start, width):
            for coords in orientations:
                bb_h, bb_w = get_bounding_box(coords)
                if r + bb_h > height or c + bb_w > width:
                    continue
                
                if can_place_fast(occupied, coords, r, c, width, height):
                    positions = place_fast(occupied, coords, r, c, width)
                    
                    if solve_optimized(occupied, presents, width, height, idx + 1, r * width + c):
                        return True
                    
                    remove_fast(occupied, positions)
    
    return False

def impossible_by_area(width, height, shapes, counts):
    total_cells_needed = 0
    for shape_idx, count in enumerate(counts):
        if count > 0:
            coords = get_shape_coords(shapes[shape_idx])
            total_cells_needed += len(coords) * count
    
    return total_cells_needed > width * height

def impossible_by_dimensions(width, height, shapes, counts):
    for shape_idx, count in enumerate(counts):
        if count > 0:
            coords = get_shape_coords(shapes[shape_idx])
            orientations = get_all_ori(coords)
            
            can_fit = False
            for orient in orientations:
                bb_h, bb_w = get_bounding_box(orient)
                if bb_h <= height and bb_w <= width:
                    can_fit = True
                    break
            
            if not can_fit:
                return True  
    
    return False

def count_valid_placements(orientations, width, height, occupied):
    count = 0
    for r in range(height):
        for c in range(width):
            for coords in orientations:
                bb_h, bb_w = get_bounding_box(coords)
                if r + bb_h <= height and c + bb_w <= width:
                    if can_place_fast(occupied, coords, r, c, width, height):
                        count += 1
    return count

def preparations(shapes, counts, width, height):
    presents_info = []
    
    for shape_idx, count in enumerate(counts):
        if count > 0:
            coords = get_shape_coords(shapes[shape_idx])
            orientations = get_all_ori(coords)
            
            size = len(coords)
            flexibility = len(orientations) 
            
            for _ in range(count):
                presents_info.append({
                    'orientations': orientations,
                    'size': size,
                    'flexibility': flexibility
                })
    
    presents_info.sort(key=lambda p: (-p['size'], p['flexibility']))
    
    return [p['orientations'] for p in presents_info]

def can_fit_presents(width, height, shapes, counts):

    # checks
    if impossible_by_area(width, height, shapes, counts):
        return False
    if impossible_by_dimensions(width, height, shapes, counts):
        return False
    
    presents = preparations(shapes, counts, width, height)
    
    occupied = set()
    return solve_optimized(occupied, presents, width, height)

def part1(input_text):
    shapes, regions = parse_input(input_text)
    
    count = 0
    for width, height, counts in regions:
        if can_fit_presents(width, height, shapes, counts):
            count += 1
    
    print(count)

part1(txt)