from operator import itemgetter

freq = {}

while True:
    try:
        num = int(input())
        if not num in freq:
            freq[num] = 1
        else:
            freq[num] += 1
    except:
        break


nums = sorted([x for x in freq.items()], key=itemgetter(1), reverse=True)

print(nums)

print(f"most_common={nums[0][0] * nums[1][0] * nums[2][0]}")
print(f"least_common={nums[-1][0] * nums[-2][0] * nums[-3][0]}")

print("done")
