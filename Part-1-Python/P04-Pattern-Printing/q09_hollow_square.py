
# ? Print a hollow square of stars.

n = 5
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or i == n or j == 1 or j == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


## Code below is for a Hollow Rectangle
rows = 4
cols = 7

for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        if i == 1 or i == rows or j == 1 or j == cols:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
