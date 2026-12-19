# ? Compress a string: "aaabbc" -> "a3b2c1".

text = "aaaabbcc"
if not text:
    print("")
else:
    compressed = ""
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            compressed += text[i - 1] + str(count)
            count = 1
    compressed += text[-1] + str(count)  # Add the last character and its count
    print(compressed)
