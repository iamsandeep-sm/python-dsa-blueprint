# ? Reverse each word of a sentence, keeping the word order.
sentence = input("Enter a sentence: ")

for letter in sentence.split():
    print(letter[::-1], end=" ")


## another way to do it...........
words = sentence.split()

for word in words:
    reversed_word = ""  ## empty string to hold the backward word
    for char in word:
        reversed_word = char + reversed_word
        
    print(reversed_word, end=" ")
