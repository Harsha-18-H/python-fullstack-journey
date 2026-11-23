#4. Duplicate checker
# a = [1, 2, 3, 4, 5, 6]
# b = set(a)
# print(f"has duplictaes : {len(a) != len(b)}")

# c = [1, 2, 3, 4, 4, 5, 6, 8, 7, 7]
# d = set(c)
# print(f"has duplictaes : {len(c) != len(d)}")

a = [1, 2, 3, 4, 4, 5, 6]
if len(a) == len(set(a)):
    print("no duplicates")
else:
    print("has duplicates")