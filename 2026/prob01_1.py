file = open('data01.txt')

counts = {}

for line in file:
    id = int(line)

    if id not in counts:
        counts[id] = 0
    counts[id] += 1

s = sorted(counts, key = lambda id: -counts[id])
print(s[0] * s[1] * s[2])

# 165807936
