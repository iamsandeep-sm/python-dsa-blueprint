
# ? Print a palindromic number pyramid: 1, 121, 12321, ...

n = 5
for i in range(1, n + 1):
    for space in range(n - i):   ## this is for spaces in pyramid....
        print(" ", end="")
        
    for j in range(1, i + 1):   ## for increasing numbers
        print(j, end="")

    for j in range(i - 1, 0, -1):  ## this is for decreasing numbers
        print(j, end="")
    
    print()
