
# ? Print a right-aligned triangle of stars.

n = 5
for i in range(1, n + 1):
    for space in range(n - i): # this i write for print space at first and then print stars
        print(" ", end=" ")
        
    for j in range(1, i + 1):  # this will print the stars after the spaces
        print("*", end=" ")
    print()
    