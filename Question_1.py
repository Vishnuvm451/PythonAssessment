# Q1

std_name = 'Vishnu'
std_id = 'DS01'
age = 21
attended_class = True

marks = [89,92,79,96,88]
subjects = ('maths','english','science','python','data science')

subject_marks = {"maths"   : 89,
                 "english" : 92,
                 "science" : 79,
                 "python"  : 96,
                 "data science" : 88}

highest_mark = max(marks)
lowest_mark = min(marks)
total_marks = sum(marks)
avg_marks = total_marks / len(marks)

for i in marks:
    if i > 80:
        subs_grtr_than_80 = [i]
    i=i+1

print(f'Students details \nName : {std_name}\nStudent ID : {std_id}\nAge : {age}\nAttended All Class : {attended_class}\n')

print('Total Mark : ',total_marks)
print('Average Mark : ',avg_marks)
print('Highest Mark : ',highest_mark)
print('Lowest Mark : ',lowest_mark)
print('No. of Subject score > 80 : ',len(subs_grtr_than_80))

