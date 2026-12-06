file = open('data03.txt')
map = []

for line in file:
    line = line.strip()
    map.append(line)

width = len(line)
height = len(map)
squares = 0

def check_square(y1, x1, y2, x2):
    global squares

    # x3, y3 - left/lower corner
    x3 = x1 - y2 + y1
    y3 = y1 + x2 - x1

    # x4, y4 - right/lower corner
    x4 = x2 - y2 + y1
    y4 = y2 + x2 - x1

    if y4 >= height:
        return

    if x3 < 0:
        return

    if map[y3][x3] == '#' and map[y4][x4] == '#':
        squares += 1

for y1 in range(height):
    for x1 in range(width):
        if map[y1][x1] == '#':
            # look for another # to the right and at or below this line
            for y2 in range(y1, height):
                for x2 in range(x1 + 1, width):
                    if map[y2][x2] == '#':
                        # found a pair on one line
                        check_square(y1, x1, y2, x2)

print(f"found {squares} squares")
