#3. Largest number
nums = [1,2,34,12,55,93,81]
largest = nums[0]

for num in nums:
    if num > largest:
        largest = num
print(largest)