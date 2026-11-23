#2. Common animals
animals = ["lion", "cat", "dog", "elephant","cow", "giraffe"]
domestic_animals = ["cat", "dog", "horse", "sheep", "cow"]

common_animals = set(animals).intersection(domestic_animals)
print(common_animals)