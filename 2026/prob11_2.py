import re

def parse(line):
    m = re.search(r"^acc = (.*?)( if acc (<|>) (-?\d+))?$", line)
    if not m:
        print(f"Error: {line}")
        raise
    exp = m.group(1)

    comparison = m.group(3)
    if comparison:
        comparisee = int(m.group(4))
    else:
        comparisee = None

    m = re.search(r"acc \+ (-?\d+)", exp)
    subtract = None
    if m:
        subtract = int(m.group(1))

    m = re.search(r"(-?\d+) - acc", exp)
    subtract_from = None
    if m:
        subtract_from = int(m.group(1))

    return (subtract, subtract_from, comparison, comparisee)

def rev_one(acc, line):
    (subtract, subtract_from, comparison, comparisee) = parse(line)
    return rev_one_parsed(acc, subtract, subtract_from, comparison, comparisee)

def rev_one_parsed(acc, subtract, subtract_from, comparison, comparisee):
    if subtract != None:
        acc0 = acc - subtract
    elif subtract_from != None:
        acc0 = subtract_from - acc
    else:
        raise

    possibilities = []

    if comparison == "<" and acc >= int(comparisee) or \
       comparison == ">" and acc <= int(comparisee):
        # possible without changing
        possibilities.append(acc)

    if comparison == None or \
       comparison == "<" and acc0 < int(comparisee) or \
       comparison == ">" and acc0 > int(comparisee):
        # possible with changing
        possibilities.append(acc0)

    return sorted(possibilities)

def run(acc_set, line):
    (subtract, subtract_from, comparison, comparisee) = parse(line)

    all_values = set()
    for acc in acc_set:
        new_values = rev_one_parsed(acc, subtract, subtract_from, comparison, comparisee)
        for v in new_values:
            all_values.add(v)
    return all_values

def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

assert_equal(rev_one(1, "acc = acc + 1"), [0])
assert_equal(rev_one(1, "acc = 10 - acc"), [9])
assert_equal(rev_one(1, "acc = acc + 1 if acc < 1"), [0, 1])
assert_equal(rev_one(1, "acc = acc + 1 if acc > 1"), [1])
assert_equal(rev_one(1, "acc = acc + 1 if acc > 0"), [])
assert_equal(rev_one(1, "acc = acc + 1 if acc < 2"), [0])
assert_equal(rev_one(1, "acc = 10 - acc if acc < 2"), [])
assert_equal(rev_one(1, "acc = 10 - acc if acc > -1"), [9])
assert_equal(rev_one(1, "acc = 10 - acc if acc < -1"), [1])

assert_equal(run({0, 1}, "acc = acc + 1 if acc < 1"), {-1, 0, 1})
assert_equal(run([9, 9, 8, 8], "acc = acc + 0"), {8, 9})

file = open('data11.txt')

acc = {2026}

for line in reversed(list(file)):
    acc = run(acc, line)
    print(len(acc))

print(len(acc))
