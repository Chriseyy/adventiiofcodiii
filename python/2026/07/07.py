

with open('2026/inputs/07/input.txt') as f:
# with open('2026/inputs/07/dummy_input.txt') as f:
    txt = f.read().split("\n")

# print(txt)



def part1(txt):
    
    instruc_coords = {}
    while "SHOVEL" not in instruc_coords:
        anzahl_vorher = len(instruc_coords)
        for instruc in txt:
            if "is at" in instruc:
                is_at = instruc.split(" is at ")
                if is_at[0] not in instruc_coords:
                    instruc_coords[is_at[0]] = is_at[1] 

            elif "is" in instruc and "from" in instruc:
                from_coord = instruc.split(" from ")
                is_coord = from_coord[0].split(" is ")
                is_coor = is_coord[-1].split(",")

                if from_coord[-1] in instruc_coords:
                    from_coor = instruc_coords[from_coord[-1]].split(",")
                    new_coor_x = str(int(from_coor[0]) + int(is_coor[0]))
                    new_coor_y = str(int(from_coor[1]) + int(is_coor[1]))
                    new_xy = new_coor_x+","+new_coor_y
                    instruc_coords[is_coord[0]] = new_xy

                elif is_coord[0] in instruc_coords:
                    target_coor = instruc_coords[is_coord[0]].split(",")
                    new_coor_x = str(int(target_coor[0]) - int(is_coor[0]))
                    new_coor_y = str(int(target_coor[1]) - int(is_coor[1]))
                    new_xy = new_coor_x+","+new_coor_y
                    instruc_coords[from_coord[-1]] = new_xy

            elif "is between" in instruc and "and" in instruc:
                between_split = instruc.split(" is between ")
                between_point = between_split[0]
                between_points = between_split[-1].split(" and ")

                if between_points[0] in instruc_coords and between_points[-1] in instruc_coords:
                    coord_A = instruc_coords[between_points[0]].split(",")
                    coord_B = instruc_coords[between_points[1]].split(",")
                    new_coor_x = str(int((int(coord_A[0]) + int(coord_B[0]))/2))
                    new_coor_y = str(int((int(coord_A[1]) + int(coord_B[1]))/2))
                    new_xy = new_coor_x+","+new_coor_y
                    instruc_coords[between_point] = new_xy

                elif between_point in instruc_coords and between_points[0] in instruc_coords:
                    coord_M = instruc_coords[between_point].split(",")
                    coord_A = instruc_coords[between_points[0]].split(",")
                    new_coor_x = str(int(coord_M[0]) * 2 - int(coord_A[0]))
                    new_coor_y = str(int(coord_M[1]) * 2 - int(coord_A[1]))
                    new_xy = new_coor_x+","+new_coor_y
                    instruc_coords[between_points[1]] = new_xy

                elif between_point in instruc_coords and between_points[1] in instruc_coords:
                    coord_M = instruc_coords[between_point].split(",")
                    coord_B = instruc_coords[between_points[1]].split(",")
                    new_coor_x = str(int(coord_M[0]) * 2 - int(coord_B[0]))
                    new_coor_y = str(int(coord_M[1]) * 2 - int(coord_B[1]))
                    new_xy = new_coor_x+","+new_coor_y
                    instruc_coords[between_points[0]] = new_xy

        if len(instruc_coords) == anzahl_vorher:
            print("Kommt nicht weiter! Gefunden:", len(instruc_coords))
            break

    return instruc_coords["SHOVEL"]

print(f"Part 1 SHOVEL: {part1(txt)}")


# ------------------------------------
# FFQC is +364,-120 from PNTTW
# TPFFCN is +364,-120 from PNTTW
# SVH is between VT and WVPNTG
# RVK is between VT and WVPNTG
# SCVD is -420,+229 from SNV
# SCVD is -420,+229 from FPT      -> SNV und FPT sind derselbe Punkt
# FFQC  is +364,-120 from PNTTW
# TPFFCN is +364,-120 from PNTTW  -> FFQC und TPFFCN sind derselbe Punkt
# BH is -17,+197 from TPFFCN
# BH is -17,+197 from CHDVH       -> TPFFCN = CHDVH
def part2(txt):
    alle_instrucs = [zeile for zeile in txt if zeile.strip()]

    pfeile = {}      
    mitte_von = {}  
    betweens = []    

    for instruc in alle_instrucs:
        if "is" in instruc and "from" in instruc:
            from_coord = instruc.split(" from ")
            is_coord = from_coord[0].split(" is ")
            ziel = is_coord[0]
            start = from_coord[-1]
            dx, dy = [int(v) for v in is_coord[-1].split(",")]

            pfeile.setdefault(start, []).append((ziel, dx, dy))
            pfeile.setdefault(ziel, []).append((start, -dx, -dy))

        elif "is between" in instruc and "and" in instruc:
            between_split = instruc.split(" is between ")
            mitte = between_split[0]
            a, b = between_split[-1].split(" and ")
            paar = tuple(sorted([a, b]))

            mitte_von.setdefault(paar, []).append(mitte)
            betweens.append((mitte, a, b))

    neue_regeln = set()
    for m1, a1, b1 in betweens:
        for a2, dx1, dy1 in pfeile.get(a1, []):
            for b2, dx2, dy2 in pfeile.get(b1, []):
                if (dx1, dy1) == (dx2, dy2):
                    paar = tuple(sorted([a2, b2]))
                    if paar in mitte_von:
                        for m2 in mitte_von[paar]:
                            if m2 != m1:
                                neue_regeln.add(f"{m2} is {dx1},{dy1} from {m1}")

    alle_instrucs.extend(neue_regeln)

    zwillinge = []
    merk_from = {}
    merk_between_ab = {}
    merk_between_ma = {}

    for instruc in alle_instrucs:
        if "is" in instruc and "from" in instruc:
            from_coord = instruc.split(" from ")
            is_coord = from_coord[0].split(" is ")
            ziel = is_coord[0]
            dx, dy = [int(v) for v in is_coord[-1].split(",")]
            start = from_coord[-1]

            for basis, punkt, abstand in [(start, ziel, (dx, dy)), (ziel, start, (-dx, -dy))]:
                if (basis, abstand) in merk_from:
                    anderer = merk_from[(basis, abstand)]
                    if punkt != anderer:
                        zwillinge.append((punkt, anderer))
                else:
                    merk_from[(basis, abstand)] = punkt

        elif "is between" in instruc and "and" in instruc:
            between_split = instruc.split(" is between ")
            mitte = between_split[0]
            a, b = between_split[-1].split(" and ")

            paar_ab = tuple(sorted([a, b]))
            if paar_ab in merk_between_ab:
                zwillinge.append((mitte, merk_between_ab[paar_ab]))
            else:
                merk_between_ab[paar_ab] = mitte

            for eins, zwei in [(a, b), (b, a)]:
                if (mitte, eins) in merk_between_ma:
                    zwillinge.append((zwei, merk_between_ma[(mitte, eins)]))
                else:
                    merk_between_ma[(mitte, eins)] = zwei

    instruc_coords = {}
    while "X" not in instruc_coords:
        anzahl_vorher = len(instruc_coords)

        for instruc in alle_instrucs:
            if "is at" in instruc:
                is_at = instruc.split(" is at ")
                if is_at[0] not in instruc_coords:
                    instruc_coords[is_at[0]] = is_at[1]

            elif "is" in instruc and "from" in instruc:
                from_coord = instruc.split(" from ")
                is_coord = from_coord[0].split(" is ")
                is_coor = is_coord[-1].split(",")

                if from_coord[-1] in instruc_coords:
                    from_coor = instruc_coords[from_coord[-1]].split(",")
                    new_coor_x = str(int(from_coor[0]) + int(is_coor[0]))
                    new_coor_y = str(int(from_coor[1]) + int(is_coor[1]))
                    instruc_coords[is_coord[0]] = f"{new_coor_x},{new_coor_y}"

                elif is_coord[0] in instruc_coords:
                    target_coor = instruc_coords[is_coord[0]].split(",")
                    new_coor_x = str(int(target_coor[0]) - int(is_coor[0]))
                    new_coor_y = str(int(target_coor[1]) - int(is_coor[1]))
                    instruc_coords[from_coord[-1]] = f"{new_coor_x},{new_coor_y}"

            elif "is between" in instruc and "and" in instruc:
                between_split = instruc.split(" is between ")
                between_point = between_split[0]
                between_points = between_split[-1].split(" and ")

                if between_points[0] in instruc_coords and between_points[-1] in instruc_coords:
                    coord_A = instruc_coords[between_points[0]].split(",")
                    coord_B = instruc_coords[between_points[1]].split(",")
                    new_coor_x = str((int(coord_A[0]) + int(coord_B[0])) // 2)
                    new_coor_y = str((int(coord_A[1]) + int(coord_B[1])) // 2)
                    instruc_coords[between_point] = f"{new_coor_x},{new_coor_y}"

                elif between_point in instruc_coords and between_points[0] in instruc_coords:
                    coord_M = instruc_coords[between_point].split(",")
                    coord_A = instruc_coords[between_points[0]].split(",")
                    new_coor_x = str(int(coord_M[0]) * 2 - int(coord_A[0]))
                    new_coor_y = str(int(coord_M[1]) * 2 - int(coord_A[1]))
                    instruc_coords[between_points[1]] = f"{new_coor_x},{new_coor_y}"

                elif between_point in instruc_coords and between_points[1] in instruc_coords:
                    coord_M = instruc_coords[between_point].split(",")
                    coord_B = instruc_coords[between_points[1]].split(",")
                    new_coor_x = str(int(coord_M[0]) * 2 - int(coord_B[0]))
                    new_coor_y = str(int(coord_M[1]) * 2 - int(coord_B[1]))
                    instruc_coords[between_points[0]] = f"{new_coor_x},{new_coor_y}"

        for punkt_a, punkt_b in zwillinge:
            if punkt_a in instruc_coords and punkt_b not in instruc_coords:
                instruc_coords[punkt_b] = instruc_coords[punkt_a]
            elif punkt_b in instruc_coords and punkt_a not in instruc_coords:
                instruc_coords[punkt_a] = instruc_coords[punkt_b]

        if len(instruc_coords) == anzahl_vorher:
            print("Kommt nicht weiter! Gefunden:", len(instruc_coords))
            break

    return instruc_coords["X"]

print(f"Part 2 X: {part2(txt)}")

#-----------

### numpy sol
import numpy as np

with open("2026/inputs/07/input.txt") as f:
    zeilen = [z.strip() for z in f if z.strip()]

punkte = {}
def idx(name):
    if name not in punkte:
        punkte[name] = len(punkte)
    return punkte[name]

gleichungen = []
for z in zeilen:
    if " is at " in z:
        p, xy = z.split(" is at ")
        x, y = map(int, xy.split(","))
        gleichungen.append(([(idx(p), 1)], (x, y)))

    elif " from " in z:
        links, start = z.split(" from ")
        ziel, dxy = links.split(" is ")
        dx, dy = map(int, dxy.split(","))
        gleichungen.append(([(idx(ziel), 1), (idx(start), -1)], (dx, dy)))

    elif " is between " in z:
        m, rest = z.split(" is between ")
        a, b = rest.split(" and ")
        gleichungen.append(([(idx(m), 2), (idx(a), -1), (idx(b), -1)], (0, 0)))

A = np.zeros((len(gleichungen), len(punkte)))
B = np.zeros((len(gleichungen), 2))

for reihe, (terme, (bx, by)) in enumerate(gleichungen):
    for spalte, faktor in terme:
        A[reihe, spalte] += faktor
    B[reihe] = [bx, by]

loesung, _, _, _ = np.linalg.lstsq(A, B, rcond=None)

for ziel in ["SHOVEL", "X"]:
    x, y = np.round(loesung[punkte[ziel]]).astype(int)
    print(f"{ziel}: {x},{y}")