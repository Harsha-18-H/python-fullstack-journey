#Count the digits in a number. Input 4521 gives 4

# n = 4521
# digits = 0

# while n > 0:
#     n //= 10
#     digits += 1
# print(digits)

# improved code

n = -4521
n = abs(n)

if n == 0:
    digits = 1
else:
    digits = 0
while n > 0:
    n //= 10
    digits +=1
print(digits)