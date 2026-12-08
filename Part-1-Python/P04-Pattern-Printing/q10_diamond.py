
# ? Print a diamond of stars.
## * This is the beginner code for the diamond of stars, which is a combination of the centered pyramid and the inverted centered pyramid.......
n = 5
for i in range(1, n + 1):
    for space in range(n - i):
        print(" ", end="")
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
## for the inverted centered pyramid of stars.....
for i in range(n - 1, 0, -1):
    for space in range(n - i): 
        print(" ", end="")
    for j in range(1, i + 1):
        print("*",end=" ")
    print()

## * Another way to print the diamond of stars..... the shortcut method for the same output.....
print("Another Diamond of stars using the shortcut method.....")
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)
