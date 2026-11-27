#Keep asking the user for numbers until they enter 0, then print the total and how many numbers they entered.

total = 0
count = 0

while True:
    n = int(input("enter number : "))
    if n == 0:
        break
    total += n
    count += 1
print(f"total : {total}")
print(f"count : {count}")