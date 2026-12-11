import re

def run(acc, line):
    m = re.search(r"^acc = (.*?)( if acc (<|>) (-?\d+))?$", line)
    if not m:
        print(f"Error: {line}")
        raise
    exp = m.group(1)

    comparison = m.group(3)
    comparisee = m.group(4)

    if comparison == "<" and acc >= int(comparisee):
        return acc
    if comparison == ">" and acc <= int(comparisee):
        return acc

    print(f"acc -> {exp}")
    m = re.search(r"acc \+ (-?\d+)", exp)
    if m:
        acc += int(m.group(1))
        return acc

    m = re.search(r"(-?\d+) - acc", exp)
    if m:
        acc = int(m.group(1)) - acc
        return acc
    raise

def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

assert_equal(run(1, "acc = acc + 1"), 2)
assert_equal(run(1, "acc = acc + 1 if acc < 1"), 1)
assert_equal(run(1, "acc = acc + 1 if acc > 1"), 1)
assert_equal(run(1, "acc = acc + 1 if acc > 0"), 2)
assert_equal(run(1, "acc = acc + 1 if acc < 2"), 2)
assert_equal(run(1, "acc = 10 - acc"), 9)
assert_equal(run(1, "acc = 10 - acc if acc < 2"), 9)
assert_equal(run(1, "acc = 10 - acc if acc > -1"), 9)
assert_equal(run(1, "acc = 10 - acc if acc < -1"), 1)

file = open('data11.txt')

acc = 2026

for line in file:
    acc = run(acc, line)


print(acc)
