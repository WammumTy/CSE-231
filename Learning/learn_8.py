s = input("Input ")

inx = s.find(",")

fintial = s[inx + 2:inx + 3]
lname = s[:inx]

fintial = fintial.capitalize()
lname = lname.capitalize()

print(f"{fintial}. {lname}")