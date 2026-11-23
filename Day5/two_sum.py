#5. Two Sum
nums = [2, 7, 11, 15]
target = 9
matches = {}

for i, num in enumerate(nums):
    result = target - num
    if result in matches:
        print([matches[result],i])
    else:
        matches[num] = i