#4. Prime checker
n = int(input("enter number : "))

if n <= 1:
    print("not a prime number!")
else: 
    for num in range(2, n):
        if n % num == 0:
            print("not a prime number")
            break
    else:
        print("its a prime number!")