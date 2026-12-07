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
