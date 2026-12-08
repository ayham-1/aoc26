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


def extract_password(seed, pass_start, pass_length):
    print("extracting with the following parameters: ")
    print(f"seed={seed}")
    print(f"pass_start={pass_start}")
    print(f"pass_length={pass_length}")

    password = ""

    def get_index_pair_from_step(step, seed):
        step += 1
        step_sz = int(step * (step + 1) / 2)
        length = step_sz + len(seed)
        return ((step - 1, step + step - 1), (length - step + 1 - 1, length))

    print(f"get_index_pair_from_step(4, seed)={get_index_pair_from_step(4, seed)}")

    minimum_steps = 0
    pair = get_index_pair_from_step(minimum_steps, seed)

    while pair[1][-1] < pass_start + pass_length:
        minimum_steps += 1
        pair = get_index_pair_from_step(minimum_steps, seed)

    print(f"minimum_steps={minimum_steps}")
    print(f"pair={pair}")

    lhs_section = extend_password(seed, pair[0][0], pair[0][1] - pair[0][1])
    print(f"lhs_section={lhs_section}")
    lhs_section_extract = lhs_section[
        pair[0][0]
        + abs(pass_start - pair[0][0]) : pair[0][0]
        + abs(pass_start - pair[0][0])
        + pass_length
    ]
    print(f"lhs_section_extract={lhs_section[pair[0][0] : pair[0][1]]}")

    return "".join(reversed(list(lhs_section_extract)))


password = extend_password(seed, pass_start, pass_length)

print(f"password={password}")
print(f"extended={password[pass_start-1: pass_start + pass_length - 1]}")

password = extract_password(seed, pass_start, pass_length)
# password = extract_password(seed, pass_start, pass_length)

print(f"extracted={password}")
