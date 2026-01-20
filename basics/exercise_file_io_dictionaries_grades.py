# Exercise: File I/O + dictionaries
# Save grades to file, then read and compute statistics with dictionary
# Date: 19 January 2026

# File path
FILE_NAME = "grades.txt"

# 1. Input grades and save to file 
grades = []

print("Enter grades (0-10, -1 to stop):")

while True:
    try:
        grade = float(input("Grade:"))
    except ValueError:
        print("Invalide input = please enter a number.")
        continue

    if grade == -1:
        break

    if 0 <= grade <= 10:
        grades.append(grade)
    else:
        print("Grade must be between 0 and 10 - discarded.grade")

# Save to file
with open(FILE_NAME, "w") as file:
    for g in grades:
        file.write(f"{g}\n")

    print(f"\n{len(grades)} grades saved to {FILE_NAME}.")

# 2. Read from file and compute stats 
read_grades = []

with open(FILE_NAME, "r") as file:
    for line in file:
        read_grades.append(float(line.strip()))

# 3. Statistics with dictionary for grade count
if read_grades:
    average = sum(read_grades) / len(read_grades)
    max_grade = max(read_grades)
    min_grade = min(read_grades)
    passing = sum(1 for g in read_grades if g >= 6)

# Dictionary for grade distribution
grade_count = {}
for g in read_grades:
    grade_count[g] = grade_count.get(g, 0) + 1

print("\nGrade statistics:")
print(f"Number of grades: {len(read_grades)}")
print(f"Average: {average:.2f}")
print(f"Highest grade: {max_grade}")
print(f"Lowest grade: {min_grade}")
print(f"Passing grades (>=6): {passing} ({passing/len(read_grades)*100:.1f}%)")

print("\nGrade distribution:")
for g in sorted(grade_count.keys()):
    print(f"   {g}: {grade_count[g]} times")
else:
    print("\nNo grades were entered.")



