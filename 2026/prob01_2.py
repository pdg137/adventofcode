from collections import defaultdict
from functools import reduce

file = open('data01.txt')

counts = defaultdict(lambda: 0)

for line in file:
    id = int(line)
    counts[id] += 1

s = sorted(counts, key = counts.get)

def product(l):
    return reduce(lambda x, y: x * y, l)

answer = product(s[slice(0,3)])
print(answer)

# 302342992
