#2. Sum of numbers
nums = []
total = 0

while True:
    number = int(input("Enter numbers : "))
    nums.append(number)
    if len(nums) == 5:
        break

for num in nums:
    total += num
print(f"Sum of all numbers : {sum}")