file = open('data03.txt')
map = []

for line in file:
    line = line.strip()
    map.append(line)

width = len(line)
height = len(map)
squares = 0

def check_square(y1, x1, x2):
    global squares

    y2 = y1 + x2 - x1
    if y2 >= height:
        return
    if map[y2][x1] == '#' and map[y2][x2] == '#':
        squares += 1

for y1 in range(height):
    for x1 in range(width):
        if map[y1][x1] == '#':
            for x2 in range(x1 + 1, width):
                if map[y1][x2] == '#':
                    # found a pair on one line
                    check_square(y1, x1, x2)

print(f"found {squares} squares")

# -> found 411 squares
