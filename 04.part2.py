from typing import final

barcode = []

colors = list("roygbv")

while True:
    line = input()
    if line == "":
        break
    barcode += list(line)

print(f"{barcode}")

total_insertions = 0

print(f"barcode={barcode}")


for pattern_sz in range(1, len(barcode)):
    insertions = 0
    is_correct = True

    # print(f"pattern_sz={pattern_sz}")

    wrapped = [[] for _ in range(pattern_sz)]

    counter = 0
    for i in range(len(barcode)):
        wrapped[counter].append(barcode[i])
        counter += 1
        counter %= pattern_sz

    # print(f"wrapped={wrapped}")

    pattern = []
    for slice in wrapped:
        knowns = list(set(slice))
        if "?" in knowns:
            knowns.remove("?")

        # print(f"knowns={knowns}")

        if len(knowns) == 0:
            pattern.append("?")
        elif len(knowns) != 1:
            is_correct = False
            break
        else:
            pattern.append(knowns[0])

    if not is_correct:
        continue

    print(f"pattern={pattern}")
    print(f"insertions={len(pattern)}")
    break
