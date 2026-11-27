#Find the sum of the digits of a number. Input 4521 gives 12.

num = 4521
total = 0

while num > 0:
    total += num % 10
    num //= 10
print(total)