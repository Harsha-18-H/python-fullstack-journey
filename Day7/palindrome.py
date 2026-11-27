#Check if a number is a palindrome, using a while loop and no string conversion. For example, 121 is a palindrome and 123 is not.

n = 121
num = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit 
    n = n // 10
if reverse == num:
    print(" it's a palindrome!")
else:
    print("not a palindrome!")