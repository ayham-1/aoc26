barcodes = []

colors = list("roygbv")

while True:
    line = input()
    if line == "":
        break
    barcodes.append(list(line))

total_insertions = 0

for barcode in barcodes:
    print(f"barcode={barcode}")

    for pattern_sz in range(1, len(barcode) + 1):
        base_pattern = [barcode[i] for i in range(pattern_sz)]

        # print(f"base_pattern={base_pattern}")

        # generate all possible patterns
        patterns = []
        unknowns_count = base_pattern.count("?")
        if unknowns_count == 0:
            patterns.append(base_pattern)
        else:
            unknown_counters = [0 for _ in range(unknowns_count + 1)]
            while unknown_counters[-1] != len(colors):
                pattern = list(base_pattern)

                unknown_index = 0
                for i in range(len(pattern)):
                    if pattern[i] == "?":
                        pattern[i] = colors[unknown_counters[unknown_index]]
                        unknown_index += 1

                # print(f"pattern={pattern}")
                patterns.append(pattern)

                if unknown_counters[0] != len(colors):
                    unknown_counters[0] += 1

                for i in range(1, len(unknown_counters)):
                    if unknown_counters[i - 1] == len(colors):
                        unknown_counters[i] += 1
                        unknown_counters[i - 1] = 0

                # print(f"unknown_counters={unknown_counters}")

        # print(f"len(patterns)={len(patterns)}")

        # check if any pattern can repeat
        found = False
        insertions = 0
        for pattern in patterns:
            multiples = int(len(barcode) / len(pattern))

            pattern_generated = pattern * (multiples + 1)

            # print(f"pattern={pattern}")
            # print(f"barcode={barcode}")

            same = True
            for i in range(len(barcode)):
                # print(f"barcode[{i}]={barcode[i]}")
                # print(f"pattern_generated[{i}]={pattern_generated[i]}")

                if barcode[i] == "?":
                    continue
                if barcode[i] != pattern_generated[i]:
                    same = False
                    break

            if same:
                found = True
                insertions = len(pattern)
                print(f"pattern={pattern}")
                break

        if found:
            total_insertions += insertions
            break

print(f"total_insertions={total_insertions}")
