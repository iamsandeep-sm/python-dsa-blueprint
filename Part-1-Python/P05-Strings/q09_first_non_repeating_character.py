# ? Find the first non-repeating character in a string.
text = input("Enter any text: ")

for char in text:
    if text.count(char) == 1:
        print(f"The first non repeating character is: {char}")
        break
else:
    print("There is no non repeating character in the given text.")
