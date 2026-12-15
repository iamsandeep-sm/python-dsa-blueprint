# ? Check whether two strings are anagrams.
word1 = input("Enter your first word: ")
word2 = input("Enter your second word: ")
if sorted(word1.lower()) == sorted(word2.lower()):
    print("This is anagrams")
else:
    print("This is not anagrams")


## the better code to handle then spaces and miss typing by any user.....
'''
word1 = input("Enter your first word: ")
word2 = input("Enter your second word: ")

# this will remove spaces and convert word into lowercase....
clean1 = word1.replace(" ", "").lower()
clean2 = word2.replace(" ", "").lower()

if sorted(clean1) == sorted(clean2):
    print("This is anagrams")
else:
    print("This is not anagrams")

'''
