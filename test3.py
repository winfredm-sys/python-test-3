students = {
    'id1': {'name': 'ethan', 'class': 'V', 'subject integration': 'history, math, english'},
    'id2': {'name': 'wallace', 'class': 'V', 'subject integration': 'history, math, english'},
    'id3': {'name': 'asha', 'class': 'V', 'subject integration': 'history, math, english'},
    'id5': {'name': 'john', 'class': 'V', 'subject integration': 'history, math, english'},
    'id4': {'name': 'sara', 'class': 'V', 'subject integration': 'history, math, english'}
}
# caculate the average of the number of subjects for each student
totalsubjects = 0
for student_id, details in students.items():
    subjects = details['subject integration']
    totalsubjects += len(subjects)
    average_subjects = totalsubjects / len(students)
    print("average number of subjects for each student is:", average_subjects)
    student1 = students['id1']
    print("student1 details:", student1)
    student1['total_marks'] = 90
    student2 = students['id2']
    student2['total_marks'] = 85
