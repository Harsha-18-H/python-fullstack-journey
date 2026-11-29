#Print a pyramid of 5 rows:
r = 5
for i in range(1,r+1):
    for j in range(r - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()