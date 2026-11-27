#Print the Fibonacci series up to n terms. Input 7 gives 0 1 1 2 3 5 8.

n = 7
a = 0
b = 1
count = 0

while count < n:
    print(a)
    next_sum = a + b
    a = b
    b = next_sum
    count += 1