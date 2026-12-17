# ? Find the first non-repeating character in a string.
text = input("Enter any text: ")

for char in text:
    if text.count(char) == 1:
        print(f"The first non repeating character is: {char}")
        break
else:
    print("There is no non repeating character in the given text.")


## ? code for find most repeated character in a string.....

text = input("Enter any text: ")
max_count = 0
most_repeated_char = ""
for char in text:
    count = text.count(char)
    if count > max_count:
        max_count = count
        most_repeated_char = char

print(f"The most repeated character is: {most_repeated_char} with a count of {max_count}")
