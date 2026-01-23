# Exercise: OOP Inheritance & method overriding
# Base class Person + derived Student class with grade management
# Date: 23 January 2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        """Introduce the person."""
        return f"Hi, I'm {self.name}, {self.age} years old."


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call parent constructor
        self.student_id = student_id
        self.grades = []  # Empty list for grades
    
    def add_grade(self, grade):
        """Add a grade if valid (0-10)."""
        if 0 <= grade <= 10:
            self.grades.append(grade)
            print(f"Grade {grade} added for {self.name} (ID: {self.student_id})")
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
    
    def introduce(self):
        """Override parent method with student-specific intro."""
        base_intro = super().introduce()
        return f"{base_intro} I'm a student (ID: {self.student_id})."


# Example usage
student1 = Student("Enrico Dorta", 34, "ENR001")
student1.add_grade(7)
student1.add_grade(8)
student1.add_grade(5.5)

print("\nIntroduction:", student1.introduce())
print("Grades:", student1.grades)
print("Average:", f"{student1.calculate_average():.2f}")
print("Status:", student1.get_status())