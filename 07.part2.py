import z3

lines = []

while True:
    line = input()
    if line == "":
        break

    line = line.split(" ")
    lines.append(line)

s = z3.Solver()

for line in lines:
    if "at" in line:
        coords = line[-1].split(",")
        orig = line[0]

        s.add(z3.Real(orig + "_x") == int(coords[0]))
        s.add(z3.Real(orig + "_y") == int(coords[1]))

    elif "from" in line:
        point = line[0]
        orig = line[-1]
        offset = line[-3].split(",")

        s.add(z3.Real(point + "_x") == z3.Real(orig + "_x") + int(offset[0]))
        s.add(z3.Real(point + "_y") == z3.Real(orig + "_y") + int(offset[1]))

    elif "between" in line:
        loc1 = line[-1]
        loc2 = line[-3]
        point = line[0]

        s.add(
            2 * z3.Real(point + "_x") == (z3.Real(loc1 + "_x") + z3.Real(loc2 + "_x"))
        )
        s.add(
            2 * z3.Real(point + "_y") == (z3.Real(loc1 + "_y") + z3.Real(loc2 + "_y"))
        )


print(s)

if s.check() == z3.sat:
    model = s.model()
    px = model.evaluate(z3.Real("SHOVEL_x"))
    py = model.evaluate(z3.Real("SHOVEL_y"))
    print(f"SHOVEL=({px}, {py})")

    px = model.evaluate(z3.Real("X_x"))
    py = model.evaluate(z3.Real("X_y"))
    print(f"X=({px}, {py})")
else:
    print("No solution found (unsat).")
