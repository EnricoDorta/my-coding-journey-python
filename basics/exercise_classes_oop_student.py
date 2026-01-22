# Exercise: Classes & OOP basics
# Define a Student class with methods for grades management
# Date: 22 January 2026

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.grades = []  # Empty list for grades
    
    def add_grade(self, grade):
        """Add a grade to the list if valid (0-10)."""
        if 0 <= grade <= 10:
            self.grades.append(grade)
            print(f"Grade {grade} added for {self.name}")
        else:
            print("Invalid grade - must be between 0 and 10")
    
    def calculate_average(self):
        """Compute average of grades."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
    
    def get_status(self):
        """Determine if passing (average >=6)."""
        avg = self.calculate_average()
        return "Passing" if avg >= 6 else "Needs improvement"


# Example usage
student1 = Student("Enrico Dorta", 34)
student1.add_grade(7)
student1.add_grade(8)
student1.add_grade(5.5)

print(f"\nStudent: {student1.name}, Age: {student1.age}")
print(f"Grades: {student1.grades}")
print(f"Average: {student1.calculate_average():.2f}")
print(f"Status: {student1.get_status()}")