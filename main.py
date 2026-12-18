student1 = {"name": "David", "age": 15, "grades": {"Math": 92, "Physics": 88, "Science": 95 , "English": 90, }}
student2 = {"name": "Eva", "age": 16, "grades": {"Math": 85, "Physics": 90, "Science": 88 , "English": 92, }}
student3 = {"name": "Charlie", "age": 15, "grades": {"Math": 85, "Physics": 89, "Science": 88 , "English": 90, }}
student4 = {"name": "Alice", "age": 17, "grades": {"Math": 88, "Physics": 84, "Science": 90 , "English": 85, }} 
student5 = {"name": "Bob", "age": 16, "grades": {"Math": 78, "Physics": 82, "Science": 80 , "English": 75, }}
students = [student1, student2, student3, student4, student5]

def calculate_average_grade(student):
    grades = student["grades"]
    average = sum(grades.values()) / len(grades)
    return average

for student in students:
    average_grade = calculate_average_grade(student)
    print(f"{student['name']}'s average grade is: {average_grade:.2f}")

for student in students:
    average_grade = calculate_average_grade(student)
    sorted_grades = sorted(student["grades"].items(), key=lambda x: x[1], reverse=True)
    print(f"{student['name']}'s average grades (sorted): {sorted_grades}")