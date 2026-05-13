# Student Grade Calculator

name = input("Enter student name: ")
marks1 = float(input("Enter mark for subject 1: "))
marks2 = float(input("Enter mark for subject 2: "))
marks3 = float(input("Enter mark for subject 3: "))

total = marks1 + marks2 + marks3
average = total / 3

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average:", round(average, 2))

if average >= 90:
    print("Grade: A+")
elif average >= 75:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")