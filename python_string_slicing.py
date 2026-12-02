
# ==========================================
# Python Strings: Indexing, Slicing and Methods
# ==========================================

# 1. String slicing

text = "I LOVE PYTHON"
print(text[7:])

name = "COMPUTER"
print(name[::-1])

word = "PROGRAMMING"
print(word[::2])


# 2. Changing the case of strings

a = "shingadia aakash manojbhai"

print(a.upper())
print(a.lower())
print(a.title())


# 3. Removing spaces

text = "    Python Programming    "
print(text.strip())


# 4. Counting characters

text = "banana and apple"
print(text.count("a"))


# 5. Replacing words

text = "Java is popular. Java is powerful."
print(text.replace("Java", "python"))


# 6. Replacing words without case sensitivity
# (Using title() to standardize the text)

text = "Python python PYTHON Python"
c = text.title()
print(c.replace("Python", "Java"))


# 7. Checking the ending of a string

mail = "aakash@gmail.com"
print(mail.endswith("@gmail.com"))


# 8. Reversing words in a sentence

sentence = "Python is very interesting"

word = sentence.split()
print(word)

rev = word[::-1]
print(rev)

a = " ".join(rev)
print(a)


# 9. Finding the position of a word

sentence = input("Enter a sentence: ")
word = input("Enter a word: ")

position = sentence.lower().find(word.lower())

if position == -1:
    print("Word not found")
else:
    print("Position is:", position)


# 10. Counting characters in a sentence

sentence = input("Enter a sentence: ")
character = input("Enter a character: ")

print("Total characters:", len(sentence))
