#4. Remove duplicates
duplicates = [10, 20, 10, 30, 20, 40]
nums = []

for num in duplicates:
    if num not in nums:
        nums.append(num)
print(nums)