# Task 3: Even Numbers Filter

# Create a list of 10 integers
numbers = [12, 7, 8, 15, 20, 3, 14, 9, 6, 11]

# Create a new empty list for even numbers
even_numbers = []

# Check each number and add even numbers to the new list
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

# Display the original and filtered lists
print("Original List:", numbers)
print("Even Numbers:", even_numbers)
