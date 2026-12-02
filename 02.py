program = input()

waypoints = list("roygbv")
dwaypoints = list("roygbvroygbv")

print(dwaypoints)
print(waypoints)


def partA():
    traveled = 0
    waypoint_position = 0

    for c in program:
        traveled += 1
        waypoint_position += 1

        # find the position till next occurring c
        while True:
            if dwaypoints[waypoint_position] == c:
                break
            waypoint_position += 1
            traveled += 1

            if waypoint_position >= len(dwaypoints):
                waypoint_position = 0

        if waypoint_position >= len(waypoints):
            waypoint_position %= len(waypoints)

    print(f"traveled={traveled}")


def partB():
    insts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    possible_c = {
        "r": list("vbgyo"),
        "o": list("rvbgy"),
        "y": list("orvbg"),
        "g": list("yorvb"),
        "b": list("gyorv"),
        "v": list("bgyor"),
    }

    for c in program:
        insts[c] += 1

    traveled = 0
    waypoint_position = 0

    for i in range(len(program)):
        c = ""

        # always prefer the current waypoint for the next waypoint
        if insts[dwaypoints[waypoint_position]] > 0:
            c = dwaypoints[waypoint_position]
            insts[dwaypoints[waypoint_position]] -= 1
        else:
            for possible in possible_c[dwaypoints[waypoint_position]]:
                if insts[possible] > 0:
                    c = possible
                    insts[possible] -= 1
                    break

        traveled += 1
        waypoint_position += 1

        # find the position till next occurring c
        while True:
            if dwaypoints[waypoint_position] == c:
                break
            waypoint_position += 1
            traveled += 1

            if waypoint_position >= len(dwaypoints):
                waypoint_position = 0

        if waypoint_position >= len(waypoints):
            waypoint_position %= len(waypoints)

    print(f"rearranged_travel={traveled}")


partA()
partB()

print("done")
