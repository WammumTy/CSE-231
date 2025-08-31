students = {
    "Alice": {"Math": 85, "English": 90, "Science": 88},
    "Bob": {"Math": 78, "English": 83, "Science": 80}
}

inp_act = ":~ Choose an action (1) Add Student (2) Update Grade (3) View All (4) Average Grade (5) Exit ~:"
inp_name = ":~ Enter student name ~:"
inp_subject = ":~ Enter subject ~:"
inp_grade = ":~ Enter grade ~:"

act = int(input(inp_act))
try:
    if act == 1:
        name = input(inp_name)
        students[name] = {"Math":[], "English":[], "Science":[]}
        subject = input(inp_subject)
        if subject not in students[name]:
                print("This subject dont real man")
        else:
            grade = int(input(inp_grade))
            students[name][subject] = grade
            print("Student added!")
    if act == 2:
        name = input(inp_name)
        if name not in students:
            print("This homie dont real man")
        else:
            subject = input(inp_subject)
            grade = int(input(inp_grade))
            students[name][subject] = grade  
    if act == 3:
        print(students) 
    if act == 4:
        name = input(inp_name)
        if name not in students:
            print("This homie dont real man")
        else:
            grades = students[name].values()
            if grades:
                avergae_grdae = sum(grades)/len(grades)
                print("Average grade for this student is:", avergae_grdae)
            else:
                print("This homie dumb asf")
    if act == 5:
         exit()


except:
    print("Broke :(")

print(students) 