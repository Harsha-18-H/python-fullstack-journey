#return n! using a loop
def factorial(n):
    total = 1
    for num in range(1, n+1):
        total *= num
    return total

print(factorial(5))