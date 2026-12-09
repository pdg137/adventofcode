import re
import math

file = open("data07.txt")

location = {}
equations = []

for line in file:
    line = line.strip()

    # given point
    m = re.search(r"^(\w+) is at (\d+),(\d+)$", line)
    if m:
        p1 = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        equations.append({"constant": (x, y), p1: 1})
        continue

    m = re.search(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$", line)
    if m:
        p1 = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        p2 = m.group(4)

        # Put in standard form:
        # p1 = (x,y) + p2
        # p1 - p2 = (x,y)
        equations.append({"constant": (x, y), p1: +1, p2: -1})
        continue

    m = re.search(r"^(\w+) is between (\w+) and (\w+)$", line)
    if m:
        p1 = m.group(1)
        p2 = m.group(2)
        p3 = m.group(3)

        # Put in standard form:
        # p1 = p2/2 + p3/2
        # 2 * p1 - p2 - p3 = 0
        equations.append({"constant": (0,0), p1: 2, p2: -1, p3: -1})
        continue

    raise

#print(equations)

goal = "X"
while True:
    changed = False

    # Eliminate points (but not the goal!)
    # Try to get the simplest ones (substitutions) first.
    for e in equations: #sorted(equations, key = lambda eq: len(eq)):
        print(f"eliminating with {e}")
        # c = k p1 + ...
        c = e["constant"]
        del(e["constant"])

        # Find the first non-goal point to eliminate.
        p1 = sorted(list(e), key = lambda p: p == goal)[0]

        k = e[p1]
        del(e[p1])
        if p1 == goal:
            # This equation reveals the goal!
            print(f"found {c} = {k} * {goal}")
            if c[0] % k != 0 or c[1] % k != 0:
                raise
            print(f"{goal} = {c[0]//k},{c[1]//k}")
            break

        print(f"using {c} = {k} * {p1} ...")

        equations.remove(e)
        for e2 in equations:
            if p1 not in e2:
                continue
            print(f"old: {e2}")
            k2 = e2[p1]
            gcd = math.gcd(k, k2)
            a2 = k2//gcd
            a = k//gcd

            # replace e2 -> a * e2 - a2 * e
            for p2 in e2:
                if p2 == "constant":
                    e2[p2] = (a * e2[p2][0] - a2 * c[0], a * e2[p2][1] - a2 * c[1])
                elif p2 == p1:
                    e2[p2] = 0 # a * e2[p2] - a2 * k ---> eliminates, delete after
                else:
                    if p2 in e:
                        e2[p2] = a * e2[p2] - a2 * e[p2]
                    else:
                        e2[p2] = a * e2[p2]
            for other_p in e:
                if other_p not in e2:
                    e2[other_p] = - a2 * e[other_p]

            # delete zeros
            deleted = True
            while deleted:
                deleted = False
                for p2 in e2:
                    if e2[p2] == 0:
                        del e2[p2]
                        deleted = True
                        break

            print(f"new: {e2}")
        changed = True
        break
    if changed:
        continue

    print("nothing else to do")
    print(f"{len(equations)} left")
    break

print(f"{len(equations)} equations remain")

# -> X = 17537,13787
