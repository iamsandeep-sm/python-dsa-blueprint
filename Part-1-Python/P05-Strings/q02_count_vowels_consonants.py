# ? Count the vowels and consonants in a string.
msg = input("Enter your msg: ")
vowels = "aeiouAEIOU"
count_vowel = 0
count_consonant = 0

for char in msg:
    if char.isalpha():
        if char in vowels:
            count_vowel += 1
        else:
            count_consonant += 1
            
print(f"Number of vowels: {count_vowel}")
print(f"Number of consonants: {count_consonant}")
