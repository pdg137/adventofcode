track = 'roygbv'

def get_pos(color):
    return track.index(color)

def move(pos, i):
    goal = get_pos(i) - pos
    return (goal - 1) % 6 + 1

def run(program):
    dist = 0
    for i in program:
        dist += move(dist, i)
    return dist

def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

assert_equal(len(track), 6)

assert_equal(get_pos('r'), 0)

assert_equal(move(0, 'o'), 1)
assert_equal(move(1, 'y'), 1)
assert_equal(move(1, 'r'), 5) # test wrapping around
assert_equal(move(0, 'r'), 6) # harder test of wrapping

# given test cases
assert_equal(run('obbvb'), 16)
assert_equal(run('roygbv'), 11)
assert_equal(run('vbgyor'), 30)
assert_equal(run('vvvvvv'), 35)

# final program
program = open('data02.txt').read().strip()
print(run(program))

# -> 3686
