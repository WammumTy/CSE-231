everybody = []
sumof = 0

try: 
    with open("birthdays.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            line = line.split(",")
            person = (line[0].strip(), (2025 - int(line[1].strip())))
            everybody.append(person)
        everybody.sort(key=lambda x: x[1])
        print(everybody[-1])
        print(everybody[0])
        print(round((sum( x[1] for x in everybody))/len(everybody),2))
        
except:
    print("brek")

