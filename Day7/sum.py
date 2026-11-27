#Find the sum of the numbers from 1 to n, where the user enters n.

n = int(input("enter number : "))
i = 1
total = 0

while i <= n:
    total += i
    i += 1
print(total)