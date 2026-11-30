# fibbonacci
def fibonacci(n):
    a = 0
    b = 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a+b
    return result

print(fibonacci(7))
print(fibonacci(0))
print(fibonacci(1))