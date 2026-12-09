import re

file = open("data07.txt")

location = {}
relative = {}
between = {}

for line in file:
    line = line.strip()

    # given point
    m = re.search(r"^(\w+) is at (\d+),(\d+)$", line)
    if m:
        p1 = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        location[p1] = (x, y)
        next

    m = re.search(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$", line)
    if m:
        p1 = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        p2 = m.group(4)
        relative[p1] = (x, y, p2)
        next

    m = re.search(r"^(\w+) is between (\w+) and (\w+)$", line)
    if m:
        p1 = m.group(1)
        p2 = m.group(2)
        p3 = m.group(3)
        between[p1] = (p2, p3)

print(location)
print(relative)
print(between)

while "SHOVEL" not in location:
    changed = False

    for p1 in relative:
        (x, y, p2) = relative[p1]
        if p2 in location:
            l2 = location[p2]
            location[p1] = (x + l2[0], y + l2[1])
            del relative[p1]
            print(f"found {p1} at {location[p1]}")
            changed = True
            break

    for p1 in between:
        (p2, p3) = between[p1]
        if p2 in location and p3 in location:
            l2 = location[p2]
            l3 = location[p3]
            location[p1] = ((l2[0] + l3[0])//2, (l2[1] + l3[1])//2)
            del between[p1]
            print(f"found {p1} at {location[p1]}")
            changed = True
            break

    if not changed:
        print("nothing else to do")
        break

# -> found SHOVEL at (19959, 11185)
