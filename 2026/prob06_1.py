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

while len(map) > 1:
    edges = []
    for n in map:
        if len(map[n]) < 4:
            edges.append(n)

    # remove them
    for n in edges:
        del map[n]
        for m in map:
            if n in map[m]:
                map[m].remove(n)

print(map)
