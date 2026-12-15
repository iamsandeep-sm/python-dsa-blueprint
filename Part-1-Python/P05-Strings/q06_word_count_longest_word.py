# ? Count the words in a sentence and find the longest word.
sentence = input("Enter any sentence: ")
words = sentence.split() ## the split() method splits a string into a list where each word is a list item by default, it splits by space.
count_words = len(words)
longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print(f"The total words in this sentence is -> {count_words}")
print(f"The longest word in this sentence is -> {longest_word}")