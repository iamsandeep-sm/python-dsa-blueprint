
# ? Print a centered pyramid of stars.

n = 5
for i in range(1, n + 1):
    for space in range(n - i):
        print(" ", end="") # last program mein se isme bss space remove karna h, toh stars poora right mein jaane ke bajaye beech (center) mein ruk jayenge!
        
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
