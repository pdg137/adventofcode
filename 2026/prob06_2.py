file = open('data06.txt')

map = {}

def link(n, m):
    if n not in map:
        map[n] = []
    if m not in map[n]:
        map[n].append(m)

for line in file:
    (first,rest) = line.strip().split("-")
    n = int(first)
    others = [int(s) for s in rest.split(",")]
    for m in others:
        link(n, m)
        link(m, n)

def find_distances(n):
    d = {}
    queue = [n]
    dist = 0
    while len(queue) > 0:
        new_queue = []
        for i in queue:
            d[i] = dist
            for i2 in map[i]:
                if not (i2 in d or i2 in queue or i2 in new_queue):
                    new_queue.append(i2)
        queue = new_queue
        dist += 1
    return d

# Find corners
corners = []
for n in map:
    if len(map[n]) == 2:
        corners.append(n)
print(f"corners: {corners}")

# Establish coordinates
corner_distances = [find_distances(c) for c in corners]
size = min(corner_distances[0][corners[1]], corner_distances[0][corners[2]])

print(f"grid is size {size} ({len(map)} lights)")

p1 = (47,30)
p2 = (29,59)
p3 = (56,35)

# find the corners
for a in range(4):
    for b in range(4):
        if a == b:
            continue

        # x = x0 + (dul - dur)/2
        ul = corner_distances[a]
        ur = corner_distances[b]

        x0_1 = p1[0] - (ul[1] - ur[1])//2
        x0_2 = p2[0] - (ul[2] - ur[2])//2
        x0_3 = p3[0] - (ul[3] - ur[3])//2

        if x0_1 != x0_2 or x0_1 != x0_3:
            continue

        for c in range(4):
            if c in [a, b]:
                continue

            # y = y0 + (dbl - dul)/2
            bl = corner_distances[c]

            y0_1 = p1[1] - (bl[1] - ul[1])//2
            y0_2 = p2[1] - (bl[2] - ul[2])//2
            y0_3 = p3[1] - (bl[3] - ul[3])//2

            d = list({0, 1, 2, 3} - {a, b, c})[0]

            if y0_1 != y0_2 or y0_1 != y0_3:
                continue

            x0 = x0_1
            y0 = y0_1

            print(f"ul={a} ur={b} bl={c} br={d}")
            print(f"x0={x0} y0={y0}")

            x = x0 + (ul[2026] - ur[2026])//2
            y = y0 + (bl[2026] - ul[2026])//2
            print(f"{x},{y}")
