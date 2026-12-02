math_marks = float(input("Enter marks for Mathematics: "))
python_marks = float(input("Enter marks for Python: "))
chem_marks = float(input("Enter marks for Chemistry: "))

total_marks = math_marks + python_marks + chem_marks
average_marks = total_marks / 3

if average_marks >= 80:
  grade = "A"
elif average_marks >= 60:
  grade = "B"
else:
  grade = "C"

print("Student Result")
print("Mathematics Marks:", math_marks)
print("Python Marks:", python_marks)
print("Chemistry Marks:", chem_marks)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)
print("Grade:", grade)
