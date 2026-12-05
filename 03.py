map = []

while True:
    line = input()
    if line == "":
        break
    map.append(list(line))

max_N = max([len(map), len(map[0])])
max_X = len(map)
max_Y = len(map[0])

squares = 0

for N in range(1, max_N):
    for x in range(max_X):
        for y in range(max_Y):
            if x + N >= max_X:
                continue
            if y + N >= max_Y:
                continue

            if map[x][y] == "#":
                if map[x][y + N] == "#":
                    if map[x + N][y] == "#":
                        if map[x + N][y + N] == "#":
                            squares += 1

print(f"squares={squares}")

for N in range(1, max_N):
    for x in range(max_X):
        for y in range(max_Y):
            if x + N >= max_X:
                continue
            if y + N >= max_Y:
                continue

            # pick the outline of the N square,
            # then check if the edges for possible rotated squares

            for check_iter in range(1, N):
                if map[y][x + check_iter] == "#":
                    if map[y + N - check_iter][x] == "#":
                        if map[y + N][x + N - check_iter] == "#":
                            if map[y + check_iter][x + N] == "#":
                                squares += 1


print(f"with rotated squares={squares}")
