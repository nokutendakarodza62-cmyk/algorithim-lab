students = {}
while True:
    name = input ("enter student name(or 'done'to end):")


    if name == "done":
        break

    student_score =int(input("enter student score:"))
    students[name]= student_score

print ("student information")

total = 0
for name , student_score in students.items():
    print(name, ":" , student_score)
    total = total + student_score

avarage = total / len(students)

print ("class average: ", avarage)