
# ==========================================
# Python String Practice Programs
# ==========================================

# 1. Word counter and character counter

text = input("Enter a sentence: ")

new_text = text.replace(" ", "")
a = len(new_text)

print("Total characters are:", a)

word = text.split()
print("Words:", word)

count = len(word)
print("Total words are:", count)

text2 = text.lower()
print("Lowercase:", text2)

print("Occurrences of 'p':", text2.count("p"))


# 2. Vowel, consonant and digit counter

text = input("\nEnter a sentence: ")

lower = text.lower()

vowels = "aeiou"

total = 0
total1 = 0
digit = 0

for ch in lower:

    if ch in vowels:
        total += 1

    if ch.isalpha() and ch not in vowels:
        total1 += 1

    if ch.isdigit():
        digit += 1

print("Total vowels are:", total)
print("Total consonants are:", total1)
print("Total digits are:", digit)
