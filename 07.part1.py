insts = {}
insts_list = []

while True:
    line = input()
    if line == "":
        break

    splitted = line.split(" ")

    insts[splitted[0]] = splitted[1:]
    insts_list.append(splitted)

print(f"insts={insts}")


def where_is(location):
    print(f"finding={location}")

    assert location in insts

    inst = insts[location]
    print(f"inst={inst}")

    if "at" in inst:
        coords = inst[-1].split(",")
        return (int(coords[0]), int(coords[1]))
    elif "from" in inst:
        orig = where_is(inst[-1])
        coords = inst[1].split(",")
        offset = (int(coords[0]), int(coords[1]))

        return (orig[0] + offset[0], orig[1] + offset[1])

    elif "between" in inst:
        loc1 = where_is(inst[-1])
        loc2 = where_is(inst[-3])

        return (int((loc1[0] + loc2[0]) / 2), int((loc1[1] + loc2[1]) / 2))


print(f"SHOVEL={where_is("SHOVEL")}")
