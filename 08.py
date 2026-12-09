import math

seed = input().split(": ")[-1]
pass_start = int(input().split(": ")[-1])
pass_length = int(input().split(": ")[-1])


def extend_password(seed, pass_start, pass_length):
    print("extending with the following parameters: ")
    print(f"seed={seed}")
    print(f"pass_start={pass_start}")
    print(f"pass_length={pass_length}")

    password = str(seed)
    step_idx = 0
    while len(password) < pass_start + pass_length:
        slice = password[step_idx : step_idx + step_idx + 1]
        password += "".join(reversed(list(slice)))
        step_idx += 1
        # print(f"step_idx={step_idx}")
        # print(f"password={password}")

    return password


# from a reddit post lol
def extract_password(seed, pass_start, pass_length):
    print("extracting with the following parameters: ")
    print(f"seed={seed}")
    print(f"pass_start={pass_start}")
    print(f"pass_length={pass_length}")

    def find_original_idx(idx, seed):
        produced_round = math.ceil((-1 + math.sqrt(1 + 8 * (idx - len(seed) + 1))) / 2)
        idx = (
            produced_round
            + abs(idx - (produced_round * (produced_round + 1) // 2 + len(seed) - 1))
            - 1
        )
        if idx >= len(seed):
            return find_original_idx(idx, seed)
        return idx

    def find_password(start, length, seed):
        password = ""
        for i in range(length):
            password += seed[find_original_idx(start + i - 1, seed)]
        return password

    return find_password(pass_start, pass_length, seed)


password = extend_password(seed, pass_start, pass_length)

print(f"password={password}")
print(f"extended={password[pass_start-1: pass_start + pass_length - 1]}")

password = extract_password(seed, pass_start + 100000000000000, pass_length)
# password = extract_password(seed, pass_start, pass_length)

print(f"extracted={password}")
