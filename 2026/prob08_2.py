import math

f = open("data08.txt")
seed = f.readline().strip().split(": ")[1]
password_start = int(f.readline().strip().split(": ")[1]) + 100000000000000
password_length = int(f.readline().strip().split(": ")[1])

# These functions are zero-indexed
def get_group_and_pos(n):
    n_to_add = n + 1 - len(seed)

    # Find the append group it's in.
    # N = n*(n+1)/2
    # 0 = n*n + n - 2N
    # n = (-1 +- sqrt(1 + 8N))/2
    group = int(math.ceil((-1 + math.sqrt(1+8*n_to_add))/2))

    # Find its position in that group.
    last_group_end_pos = len(seed) - 1 + (group - 1)*group//2
    group_pos = n - last_group_end_pos - 1
    assert(group_pos >= 0)
    assert(group_pos < group)
    return (group, group_pos)

assert(get_group_and_pos(len(seed)) == (1, 0))
assert(get_group_and_pos(len(seed)+1) == (2, 0))
assert(get_group_and_pos(len(seed)+2) == (2, 1))
assert(get_group_and_pos(len(seed)+3) == (3, 0))

def get_letter(n):
    while n >= len(seed):
        (group, group_pos) = get_group_and_pos(n)

        # if group_pos = group - 1, n = group - 1
        n = group - 1 + group - group_pos - 1

    return seed[n]

password = ""
for i in range(password_start - 1, password_start - 1 + password_length):
    password += get_letter(i)

print(password)

# -> frwhsgfdqfrwgsdh
