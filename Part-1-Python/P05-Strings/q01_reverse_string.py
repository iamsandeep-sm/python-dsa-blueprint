# ? Reverse a string.
## Code 1
name = "sandeep"
rev_name = name[::-1]
print(rev_name)

## Code 2
name = "sandeep"
rev_name = ""
for letter in name:
    rev_name = letter + rev_name  # Puts the new letter in front
print(rev_name)

## Code 3
name = "sandeep"
rev_name = ""
for i in range( len(name)-1 , -1, -1):
    rev_name += name[i]
print(rev_name)
