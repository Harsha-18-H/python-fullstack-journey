#2. Factorial
n = int(input("enter number : "))
factorial = 1

for num in range(n, 0, -1):
    factorial = num * factorial

print(factorial)