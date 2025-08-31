with open("sample.txt", "r") as file:
    content = file.readlines()
    i = 0
    for lines in content:
        i += 1

    print(i)