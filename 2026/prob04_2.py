def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

def repeat_works(s, n):
    values = [None]*n
    for i, c in enumerate(s):
        v = values[i % n]
        if c == '?': # wildcards match anything
            continue
        if not v: # first time seeing a letter in this position
            values[i % n] = c
        elif c != v: # mismatch
            #print(f"#{i}: {c} != {v}")
            return False
    return True

assert(repeat_works('rgbrgbrgbr', 3))
assert(not repeat_works('o??v???y', 4))
assert(repeat_works('o??v???y', 5))

def min_repeat(s):
    s = s.strip()
    for n in range(1, len(s)+1):
        if repeat_works(s, n):
            return n

assert_equal(min_repeat('rgbrgbrgb'), 3)
assert_equal(min_repeat('o??v???y'), 5)
assert_equal(min_repeat('??bg?v??'), 4)
assert_equal(min_repeat('??b?????'), 1)
assert_equal(min_repeat('???'), 1)

file = open('data04.txt')

big_barcode = ''.join(map(lambda s: s.strip(), file))
total = min_repeat(big_barcode)
print(total)
