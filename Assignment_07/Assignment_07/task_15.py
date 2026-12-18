n = int(input())
students = {}
for i in range(n):
    student_id, name, major, gpa = input().split()
    students[student_id] = [name, major, float(gpa)]

for student_id, record in students.items():
    print(student_id + ":", record)
