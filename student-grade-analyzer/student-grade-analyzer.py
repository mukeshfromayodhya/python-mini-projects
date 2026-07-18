# Student details input
student_name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

mark1 = float(input("Enter marks of Subject 1: "))
mark2 = float(input("Enter marks of Subject 2: "))
mark3 = float(input("Enter marks of Subject 3: "))
mark4 = float(input("Enter marks of Subject 4: "))
mark5 = float(input("Enter marks of Subject 5: "))

# Calculation
total = mark1 + mark2 + mark3 + mark4 + mark5
percentage = total / 5

# Grade calculation
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"

# Pass or Fail
if percentage >= 40:
    result = "Pass"
else:
    result = "Fail"

# Report Card
print("\n========== REPORT CARD ==========")
print(f"Student Name : {student_name}")
print(f"Roll Number  : {roll_no}")
print(f"Total Marks  : {total}/500")
print(f"Percentage   : {percentage:.2f}%")
print(f"Grade        : {grade}")
print(f"Result       : {result}")
print("=================================")