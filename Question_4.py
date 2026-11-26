# Q4

std_name = 'Vishnu'
std_id = 'DS01'
age = 21
attended_class = True

marks = [89,92,79,96,88]



def display_students():
    print(f'Students details \nName : {std_name}\nStudent ID : {std_id}\nAge : {age}\nAttended All Class : {attended_class}\n')



def calculate_total():
    total_marks = sum(marks)
    return total_marks

def calculate_average():
    avg_marks = total_marks / len(marks)
    return avg_marks


def calculate_grade():

    if avg_marks >= 90 :
        grade = 'A'
    elif avg_marks >= 80 :
        grade = 'B'
    elif avg_marks >= 70 :
        grade = 'C'
    elif avg_marks >= 60 :
        grade = 'D'
    elif avg_marks >= 50 :
        grade = 'E'
    else:
        grade = 'Fail'
    return grade

def check_result():
    if attended_class == False:
        print('Result : Attendance Shortage')
    elif grade == 'Fail':
        print('Result : Fail')
    else:
        print('Result : Fail')


display_students()
print(' ')

total_marks = calculate_total()
print(' ')

avg_marks = calculate_average()
print(' ')

grade = calculate_grade()
print(' ')

check_result()
print(' ')

