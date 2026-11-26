#3. Reverse number
number = 3456
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
    
print(reverse)