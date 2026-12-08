
# ? Print an alphabet triangle: A, AB, ABC, ...

n = 4
for i in range(1, n + 1):
    ascii_value = 65
    for j in range(1, i + 1):
        print(chr(ascii_value), end=" ")
        ascii_value += 1
    print()

'''
• ascii_value = 65 before both loops: Keeps counting forward (A, BC, DEF, GHIJ)
• ascii_value = 65 inside the outer loop: Resets on each row (A, AB, ABC, ABCD)
'''
