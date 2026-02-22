name = input("Enter a string to reverse:" )
rev_name= ""

for i in name:
    rev_name = i + rev_name

print("Original name: ", name)
print("Reversed name: ", rev_name)