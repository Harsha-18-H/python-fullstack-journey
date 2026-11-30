# return sum of a list
def sum_list(nums):
    total = 0
    for num in nums:
        total += num
    return total

print(sum_list([2,3,4,5,6]))