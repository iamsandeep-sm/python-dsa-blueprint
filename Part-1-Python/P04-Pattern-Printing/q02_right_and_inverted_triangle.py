
# ? Print a right-angled triangle of stars, then an inverted one.
# for the right-angled triangle of stars
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
    
# for the inverted one
for i in range(n - 1, 0, -1):     #! if we do (n, 0, -1) then there will be two lines at mid
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
    