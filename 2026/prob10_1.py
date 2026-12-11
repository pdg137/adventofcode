def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

map1 = [
    "#@#",
    "#.#",
    "#S#"
    ]

def find_points(map, c):
    points = []
    for y, line in enumerate(map):
        for x, char in enumerate(line):
            if char == c:
                points.append((x,y))
    return points

def find_bots(map):
    return find_points(map, "@")

def find_shelters(map):
    return find_points(map, "S")

assert_equal(find_bots(map1), [(1,0)])
assert_equal(find_shelters(map1), [(1,2)])

def find_closest_shelter_and_dist(map, start):
    dist = {start: 0}
    d = 0
    new_points = [start]
    changed = True
    while changed:
        new_points2 = []
        changed = False
        d += 1
        for p in new_points:
            neighbors = [
                (p[0], p[1]+1),
                (p[0], p[1]-1),
                (p[0]+1, p[1]),
                (p[0]-1, p[1])
            ]
            for p2 in neighbors:
                if p2[0] < 0 or p2[0] > len(map[0]):
                    continue
                if p2[1] < 0 or p2[1] > len(map[1]):
                    continue
                if p2 in dist:
                    continue

                c = map[p2[1]][p2[0]]
                if c == "S":
                    return [p2, d]
                if c == ".":
                    dist[p2] = d
                    changed = True
                    new_points2.append(p2)

        new_points = new_points2
    raise

assert_equal(find_closest_shelter_and_dist(map1, (1,0)),
             [(1, 2), 2])

file = open('data10.txt').read()

maps = [s.split("\n") for s in file.split("\n\n")]

def analyze_map(map):
    bots = find_bots(map)
    total = 0
    for b in bots:
        s, dist = find_closest_shelter_and_dist(map, b)
        total += dist
    return total

product = 1
for map in maps:
    v = analyze_map(map)
    print(v)
    product *= v
print(f"final: {product}")
