from Student import Student

a = Student('Vijith','DS1',[92,89,70,90],True)
b = Student('Vishnu','DS2',[90,92,72,86],True)


total = a.calculate_total()
print(total)
avg_marks = a.calculate_average()
print(avg_marks)
grade = a.calculate_grade()
print(' ')
print(grade)
print(' ')
a.check_result()
print(' ')
a.display_students()
