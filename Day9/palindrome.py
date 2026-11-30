# palindrome check
def is_palindrome(text):
    text = text.lower()
    if text == text[::-1]:
        return True
    return False

print(is_palindrome("Madam"))