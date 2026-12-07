lines = []

while True:
    line = input()
    if line == "":
        break

    lines.append(line)


manual = {}

for line in lines:
    fro, connected = line.split("-")
    connected = connected.split(",")

    if fro not in manual:
        manual[fro] = connected
    else:
        for connection in connected:
            manual[fro].append(connection)

    for connection in connected:
        if not connection in manual:
            manual[connection] = [fro]
        else:
            if fro not in manual[connection]:
                manual[connection].append(fro)


print(f"manual={manual}")

corner_1 = None


for fro, connections in manual.items():
    if len(connections) == 2:
        corner_1 = fro
        break

row_1 = [corner_1]
current_id = corner_1
did_find_other_corner = False

while not did_find_other_corner:
    connections = manual[current_id]

    # print(f"current_id={current_id}")
    # print(f"connections={connections}")

    for connected_id in connections:
        if connected_id in row_1:
            continue

        # print(f"connected_id={connected_id}")

        if len(manual[connected_id]) == 3:
            row_1.append(connected_id)
            current_id = connected_id
            break
        elif len(manual[connected_id]) == 2:
            row_1.append(connected_id)
            did_find_other_corner = True
            current_id = connected_id

print(f"row_1={row_1}")

grid = [[x] for x in row_1]
visited_ids = list(row_1)
did_visit_all = False

print(f"grid={grid}")

for y in range(len(grid)):
    for x in range(len(grid)):
        connections = manual[grid[x][y]]

        for connection in connections:
            if connection in visited_ids:
                continue

            visited_ids.append(connection)

            grid[x].append(connection)

print(f"grid={grid}")

print(f"center={grid[int(len(grid)/2)][int(len(grid)/2)]}")


def find_id(id):
    for y in range(len(grid)):
        for x in range(len(grid)):
            if grid[y][x] == id:
                return (y, x)

    return (-1, -1)


coords_2026 = find_id("2026")
coords_1 = find_id("1")
coords_2 = find_id("2")
coords_3 = find_id("3")
print(f"coords_2026={coords_2026}")
print(f"coords_1={coords_1} offset={(coords_1[0]-47, coords_1[1]+30)}")
print(f"coords_2={coords_2} offset={(coords_2[0]-29, coords_2[1]+59)}")
print(f"coords_3={coords_3} offset={(coords_3[0]-56, coords_3[1]+35)}")

# 27, 45, use geogebra
