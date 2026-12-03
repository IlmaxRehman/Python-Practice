def palindrome(text):
    reverse = text[::-1]

    if text == reverse:
        return True
    else:
        return False

print(palindrome("ilma"))

