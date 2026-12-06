import re

def assert_equal(x, y):
    assert x == y, f"{x} is not equal to {y}"

## implementation of instructions
def do_append(input, arg):
    return input * 10 + arg

assert_equal(do_append(0, 1), 1)
assert_equal(do_append(47, 2), 472)

def do_times(input, arg):
    return input * arg

assert_equal(do_times(2, 3), 6)

def do_divide(input, arg):
    return input // arg

assert_equal(do_divide(20, 3), 6)
assert_equal(do_divide(118, 7), 16)

def do_replace(input, a, b):
    return int(str(input).replace(str(a),str(b)))

assert_equal(do_replace(101, 1, 8), 808)
assert_equal(do_replace(477, 4, 0), 77)
assert_equal(do_replace(0, 0, 8), 8)

def do_oct(input):
    return int('%o' % input)

assert_equal(do_oct(123), 173)
assert_equal(do_oct(173), 255)

def do_bksp(input):
    return input // 10

assert_equal(do_bksp(123), 12)

def parse_button(button):
    m = re.search(r"\[(\d+)\]", button)
    if m:
        a = int(m.group(1))
        return lambda input: do_append(input, a)

    m = re.search(r"\[\*(\d+)\]", button)
    if m:
        a = int(m.group(1))
        return lambda input: do_times(input, a)

    m = re.search(r"\[\/(\d+)\]", button)
    if m:
        a = int(m.group(1))
        return lambda input: do_divide(input, a)

    m = re.search(r"\[(\d+)->(\d+)\]", button)
    if m:
        a = int(m.group(1))
        b = int(m.group(2))
        return lambda input: do_replace(input, a, b)

    m = re.search(r"\[oct\]", button)
    if m:
        return lambda input: do_oct(input)

    m = re.search(r"\[bksp\]", button)
    if m:
        return lambda input: do_bksp(input)

assert_equal(parse_button("[8]")(123), 1238)
assert_equal(parse_button("[*8]")(2), 16)
assert_equal(parse_button("[/3]")(10), 3)
assert_equal(parse_button("[3->4]")(123), 124)
assert_equal(parse_button("[oct]")(8), 10)
assert_equal(parse_button("[bksp]")(87), 8)

l = open('data05.txt').read().split(' ')
buttons = [parse_button(b) for b in l]

buttons.append(lambda input: input) # no button

values = {0: True}

while True:
    new_values = []

    # try applying every button to every value
    for button in buttons:
        for v in values:
            v2 = button(v)
            if v2 > 9999:
                v2 = v # do nothing if it would exceed 4 digits
            if not v2 in values:
                found_new = True
                new_values.append(v2)

    for v in new_values:
        values[v] = True

    if len(new_values) == 0:
        break

print(sum(list(values)))
