import time

f = open("data08.txt")
seed = f.readline().strip().split(": ")[1]
password_start = int(f.readline().strip().split(": ")[1])
password_length = int(f.readline().strip().split(": ")[1])

copy_len = 1
copy_pos = 0
while len(seed) < password_start + password_length:
    print(seed)
    copy_substr = seed[copy_pos:copy_pos+copy_len]
    seed = seed + ''.join(reversed(copy_substr))
    copy_pos += 1
    copy_len += 1

print(seed[password_start-1:password_start+password_length-1])
# fhdfgshdrwgshqhd
