# Q2

avg_marks = float(input('Enter the Average mark : '))
attended_class = input('Are you attended all classes ? (y/n) : ')
attended_class = attended_class.lower()

if attended_class == 'y':
    attendance = True
else :
    attendance = False

if attendance == False:
    print('Attendance Shortage')

if avg_marks >= 90 and attendance == True :
    grade = 'A'
elif avg_marks >= 80 and attendance == True :
    grade = 'B'
elif avg_marks >= 70 and attendance == True :
    grade = 'C'
elif avg_marks >= 60 and attendance == True :
    grade = 'D'
elif avg_marks >= 50 and attendance == True :
    grade = 'E'
else:
    grade = 'Fail'

print('Grade : ',grade)

