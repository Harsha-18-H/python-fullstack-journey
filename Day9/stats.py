#return the minimum, maximum and average of a list
def stats(nums):
    if not nums:
        return None

    high = max(nums)
    low = min(nums)

    total = 0
    for num in nums:
        total += num
    avg = total / len(nums)
    return low, high, avg

print(stats([4,1,9,6]))
