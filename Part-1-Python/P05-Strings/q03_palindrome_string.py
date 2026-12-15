# ? Check whether a string is a palindrome.
## basic code using the strip slicing method
word = input("Enter any word: ").lower().strip()
rev_word = word[::-1]
if word == rev_word:
    print(f"The word '{word}' is palindrome")
else:
    print(f"The word '{word}' is not an palindrome")

## another code for the same problem above using the loop method
word = input("Enter any word: ").lower().strip()
rev_word = ""
for i in range( len(word) -1 , -1, -1):   
    ## len(word) - 1, -1 (stop), -1 (step) ** 
    ## the len(word) - 1 this start from last letter of the word, another -1 is for Stops right before -1, ensuring index 0 (the first character) is included and the last -1 describes the steps how the loop move -1 with each step...........
    rev_word += word[i]

if word == rev_word:
    print("This is palindrome")
else:
    print("This is not palindrome")
    