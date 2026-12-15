
# Task 1: Grade List Analyzer

# Create an empty list for quiz scores
grades = []

# Ask the user to enter 5 quiz scores
for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    grades.append(score)

# Sort the grades in ascending order
grades.sort()

# Calculate the average score
average = sum(grades) / len(grades)

# Display the results
print("\n--- Grade Results ---")
print("Sorted Grades:", grades)
print("Highest Score:", grades[-1])
print("Lowest Score:", grades[0])
print("Average Score:", round(average, 1))
