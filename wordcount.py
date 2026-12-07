
# WORD COUNT APPLICATION

from collections import Counter

text = input("Enter a sentence or paragraph: ")

# Convert text to lowercase
text = text.lower()

# Split text into words
words = text.split()

# Count words
total_words = len(words)

# Count characters (excluding spaces)
total_characters = len(text.replace(" ", ""))

# Count sentences
sentences = text.count(".") + text.count("!") + text.count("?")

# Count frequency of each word
word_frequency = Counter(words)

# Display results
print("\n===== WORD COUNT RESULT =====")

print("Total words:", total_words)
print("Total characters:", total_characters)
print("Total sentences:", sentences)

print("\nWord Frequency:")

for word, count in word_frequency.items():
    print(word, ":", count)
