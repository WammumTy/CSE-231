
def add_update(d, n, g):
    d[n] = g

def look_up(d, n):
    if n in d:
        grade = d.get(n)
        print(f"{n} has a grade of {grade}")
    else:
        print("This person dont exist homie")

def main():
    dic = {}
    print("a - Add or update a student\nl - Look up a student’s grade\nq - Quit")
    act = input("Choose: ").lower()
    if act == "a":
        name = input("Enter name:").capitalize()
        grd = int(input("Enter grade:"))
        add_update(dic, name, grd)
    if act == "l":
        name = input("Enter name:").capitalize()
        look_up(dic, name)
    if act =="q":
        exit()
if __name__ =="__main__":
    main()