try:
    with open("sample.txt", "r") as file:
        consent = file.readlines()
    copytxt = enumerate(consent, start=1)
    with open("copy.txt", "w") as copy:
        for num, line in copytxt:
            copy.write(f"{num}: {line}")

except:
    print("it broke :(")
