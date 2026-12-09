from os import wait

map = []

while True:
    line = input()
    if line == "":
        break
    map.append(list(line))

print(map)


def cost(tile, x, y):
    base = 0

    if tile == "|":
        base = 2
    elif tile == "-":
        base = 3
    elif tile == "F":
        base = 5
    elif tile == "7":
        base = 7
    elif tile == "L":
        base = 11
    elif tile == "J":
        base = 13

    cost = base * (y + 1 + (x) * 1000)

    # print(f"cost={cost}")
    # print(f"tile={tile}")

    return cost


def can_flow_horizontal(neighbor1, origin, neighbor2):
    if neighbor1 in ("-", "F", "L", ".") and neighbor2 in ("-", "7", "J", "."):
        return True
    return False


def can_flow_vertical(neighbor1, origin, neighbor2):
    if neighbor1 in ("|", "7", "F", ".") and neighbor2 in ("|", "L", "J", "."):
        return True
    return False


def can_flow_top_right(neighbor1, origin, neighbor2):
    if neighbor1 in ("|", "F", "7", ".") and neighbor2 in ("7", "-", "J", "."):
        return True
    return False


def can_flow_top_left(neighbor1, origin, neighbor2):
    if neighbor1 in ("|", "F", "7", ".") and neighbor2 in ("F", "L", "-", "."):
        return True
    return False


def can_flow_bottom_left(neighbor1, origin, neighbor2):
    if neighbor1 in ("J", "L", "|", ".") and neighbor2 in ("F", "L", "-", "."):
        return True
    return False


def can_flow_bottom_right(neighbor1, origin, neighbor2):
    if neighbor1 in ("|", "L", "J", ".") and neighbor2 in ("7", "-", "J", "."):
        return True
    return False


def partA():
    did_place = False
    time = 0

    for y in range(len(map)):
        for x in range(len(map)):
            if map[y][x] != "#" and map[y][x] != ".":
                time += cost(map[y][x], x, y)

    x = 0
    y = 0
    while True:
        if x == 0 and y == 0 and map[y][x] == ".":
            did_place = True
            map[y][x] = "F"
            time += cost("F", x, y)
        elif x == 0 and y == len(map) - 1 and map[y][x] == ".":
            did_place = True
            map[y][x] = "L"
            time += cost("L", x, y)
        elif x == len(map) - 1 and y == 0 and map[y][x] == ".":
            did_place = True
            map[y][x] = "7"
            time += cost("7", x, y)
        elif x == len(map) - 1 and y == len(map) - 1 and map[y][x] == ".":
            did_place = True
            map[y][x] = "J"
            time += cost("J", x, y)
        elif map[y][x] == ".":
            origin = map[y][x]
            found_flow_pairs = []

            # horizontal pair
            if (
                x > 0
                and x + 1 < len(map)
                and can_flow_horizontal(map[y][x - 1], origin, map[y][x + 1])
            ):
                found_flow_pairs.append([(x - 1, y), (x + 1, y), "-"])

            # vertical pair
            if (
                y > 0
                and y + 1 < len(map)
                and can_flow_vertical(map[y - 1][x], origin, map[y + 1][x])
            ):
                found_flow_pairs.append([(x, y - 1), (x, y + 1), "|"])

            # cross bottom-right
            if (
                y + 1 < len(map)
                and x + 1 < len(map)
                and can_flow_bottom_right(map[y + 1][x], origin, map[y][x + 1])
            ):
                found_flow_pairs.append([(x, y + 1), (x + 1, y), "F"])

            # cross bottom-left
            if (
                y + 1 < len(map)
                and x > 0
                and can_flow_bottom_left(map[y + 1][x], origin, map[y][x - 1])
            ):
                found_flow_pairs.append([(x, y + 1), (x - 1, y), "7"])

            # cross top-right
            if (
                y > 0
                and x + 1 < len(map)
                and can_flow_top_right(map[y - 1][x], origin, map[y][x + 1])
            ):
                found_flow_pairs.append([(x, y - 1), (x + 1, y), "L"])

            # cross top-left
            if (
                y > 0
                and x > 0
                and can_flow_top_left(map[y - 1][x], origin, map[y][x - 1])
            ):
                found_flow_pairs.append([(x, y - 1), (x - 1, y), "J"])

            # print(f"found_flow_pairs={found_flow_pairs}")
            # print(f"coords={(x, y)}")

            # if there is a flow that has no dots
            for pair in found_flow_pairs:
                # print(f"neighbor1={map[pair[0][1]][pair[0][0]]}")
                # print(f"neighbor2={map[pair[1][1]][pair[1][0]]}")
                if (
                    map[pair[0][1]][pair[0][0]] != "."
                    and map[pair[1][1]][pair[1][0]] != "."
                ):
                    did_place = True
                    map[y][x] = pair[-1]
                    time += cost(map[y][x], x, y)
                    break

            ## if there is a flow that has only one dot
            # if map[y][x] == ".":
            #    for pair in found_flow_pairs:
            #        if not (
            #            map[pair[0][1]][pair[0][0]] == "."
            #            and map[pair[1][1]][pair[1][0]] == "."
            #        ):
            #            did_place = True
            #            map[y][x] = pair[-1]
            #            time += cost(map[y][x], x, y)
            #            break

            # if there is one possibility, then we pick that
            if map[y][x] == "." and len(found_flow_pairs) == 1:
                did_place = True
                map[y][x] = found_flow_pairs[0][-1]
                time += cost(map[y][x], x, y)

        x += 1
        if x == len(map[y]):
            y += 1
            x = 0

        if y == len(map):
            x = 0
            y = 0
            if not did_place:
                break
            did_place = False

        # print(f"x={x} y={y}")

    for line in map:
        print("".join(line))
    print(f"time={time}")


partA()
