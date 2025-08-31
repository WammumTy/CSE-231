students = []

while True:
    name = input("Type your name: ")
    score = input("Type your score: ")
    if name == 'done':
        break
    try:
        score = float(score)
        student = (name, score)
        students.append(student)
    except:
        continue

print(students)
print(max(students, key = lambda x: x[1]))
print(sum(x[1] for x in students)/len(students))
