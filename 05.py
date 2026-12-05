from sys import setrecursionlimit

setrecursionlimit(1_000_000)

buttons = input().split(" ")

buttons = [x[1:-1] for x in buttons]

print(buttons)


def handle_button(display, button):
    if button == "bksp":
        if len(display) > 1:
            return display[:-1]
        else:
            return "0"
    elif button == "oct":
        return str(oct(int(display)))[2:]
    elif "->" in button:
        fro, to = button.split("->")
        return display.replace(fro, to)
    elif button[0] == "/":
        return str(int(int(display) / int(button[1:])))
    elif button[0] == "*":
        return str(int(int(display) * int(button[1:])))
    else:
        if display == "0":
            return button
        else:
            return display + button


def partB():
    numbers = set()
    choice_idx = [0] * len(buttons)
    reached = {}

    for i in range(10_000):
        reached[i] = False

    reached[0] = True

    while True:
        did_change = False

        for button in buttons:
            for i in range(len(reached)):
                reach = reached[i]
                if not reach:
                    continue

                new_number = int(handle_button(str(i), button))

                if new_number > 9999:
                    continue

                if not reached[new_number]:
                    reached[new_number] = True
                    did_change = True

        if not did_change:
            break

    result = 0

    for i, reach in reached.items():
        if reach:
            result += i

    print(result)


def partA():
    numbers = set()
    for button0 in buttons:
        display0 = handle_button("0", button0)

        # print(f"[{button0}] = {display0}")

        for button1 in buttons:
            display1 = str(handle_button(display0, button1))

            # print(f"[{button0}] [{button1}] = {display1}")

            for button2 in buttons:
                display2 = str(handle_button(display1, button2))

                # print(f"[{button0}] [{button1}] [{button2}] = {display2}")

                numbers.add(int(display2))

    print(f"len(numbers)={len(numbers)}")
    # print(f"{numbers}")
    print(sum(numbers))


print("printA")
partA()

print("printB")
partB()
