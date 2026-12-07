
# PALINDROME CHECKER

def check_palindrome(word):

    word = word.lower()

    reversed_word = word[::-1]

    if word == reversed_word:
        return True
    else:
        return False


# Get input
word = input("Enter a word: ")

# Check palindrome
if check_palindrome(word):
    print(word, "is a palindrome.")
else:
    print(word, "is not a palindrome.")
