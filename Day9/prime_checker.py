#prime checker
def is_prime(n):
    if n < 2:
        return False
    for d in range(2,n-1):
        if n % d == 0:
            return False
    return True
    
def is_prime_up_to(n):
    result = []
    for d in range(2, n+1):
        if is_prime(d):
            result.append(d)
    return result

print(is_prime(7))
print(is_prime(9))
print(is_prime(2))
print(is_prime(1))
print(is_prime_up_to(20))