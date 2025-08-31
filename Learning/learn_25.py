num = 0
try:
    with open("numbers.txt", "r") as file:
        for line in file.readlines():
            try:
                num += float(line)
            except:
                continue
except:
    print("It brek")