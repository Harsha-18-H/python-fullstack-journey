#multiplication table from 1 - 5 in one program
n = 5
for i in range(1,n+1):
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}")
    print()