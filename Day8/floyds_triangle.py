#Print Floyd's triangle with 5 rows:
r = 5
num = 0
for i in range(1, r+1):
    for j in range(1, i+1):
        num += 1
        print(num, end=" ")
    print()