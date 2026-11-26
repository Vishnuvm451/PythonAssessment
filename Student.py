


class Student():
    def __init__(self,student_name,student_id,marks,attendance_status):
        self.student_name = student_name
        self.student_id = student_id
        self._marks = marks
        self.attendance_status = attendance_status

    @property
    def marks(self):
        return self._marks
    
    def calculate_total(self):
        total= sum(self.marks)
        return total

    def calculate_average(self):
        avg = total / len(self.marks)
        return avg

    def calculate_grade(self):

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


    def check_result(self):
        if self.attendance_status == False:
            print('Result : Attendance Shortage')
        elif grade == 'Fail':
            print('Result : Fail')
        else:
            print('Result : Fail')


    def display_students(self):
        print(f'Students details \nName : {self.student_name}\nStudent ID : {self.student_id}\nMarks : {self.marks}\nAttended All Class : {self.attendance_status}\n')


