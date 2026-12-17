# ? Remove duplicate characters from a string, keeping the first occurrence.
sentence = input("Enter any sentence: ")
result = ""
for char in sentence:
    if char not in result:
        result += char
print(result)
