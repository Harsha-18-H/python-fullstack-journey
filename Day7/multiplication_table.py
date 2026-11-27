#Print the multiplication table of any number up to 10.

n = int(input("enter number : "))
i = 1

while i <= 10:
    print(f"{n} * {i}  = {n * i}")
    i +=1