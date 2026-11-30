# vowel count
def count_vowels(text):
    vowel_count = 0
    for char in text:
        if char.lower() in 'aeiou':
            vowel_count += 1
    return vowel_count

print(count_vowels("banana"))
