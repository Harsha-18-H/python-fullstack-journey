#5. List vs tuple
duplicates = [10, 20, 10, 30, 20, 40]
nums = (1,2,34,12,55,93,81)

print(duplicates[0],",",duplicates[-1])
print(nums[0],",",nums[-1])

# in list we can change the elements
# tuples cannot be mutable

# duplicates[1] = 22 --> updated list [10,22,10,30,20,40]
# nums[4] = 33 --> gives TypeError