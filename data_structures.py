print("=== Data Structures Deep Dive ===")

# List
students = ["Bijal", "Riya", "Krisha"]
print("List:", students)

# Tuple
courses = ("Python", "Java", "C++")
print("Tuple:", courses)

# Set
cities = {"Rajkot", "Ahmedabad", "Surat", "Rajkot"}
print("Set:", cities)

# Dictionary
student = {
    "name": "Bijal",
    "course": "MCA",
    "city": "Rajkot"
}
print("Dictionary:", student)

# List Comprehension
numbers = [1, 2, 3, 4, 5]
squares = [num ** 2 for num in numbers]
print("Squares:", squares)

# Nested Dictionary
students_data = {
    "student1": {
        "name": "Bijal",
        "course": "MCA"
    },
    "student2": {
        "name": "Riya",
        "course": "BCA"
    }
}

print("Nested Dictionary:")
print(students_data)