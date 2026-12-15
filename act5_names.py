
# Task 4: Name Reverser

# Create an empty list for names
names = []

# Ask the user to enter 5 names
for i in range(5):
    name = input(f"Enter name {i + 1}: ")
    names.append(name)

# Display names in reverse order using slicing
print("\nNames in Reverse Order:", names[::-1])

# Display names in alphabetical order
print("Names in Alphabetical Order:", sorted(names))

# Display the original list to show it remains unchanged
print("Original List:", names)
