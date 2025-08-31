try:
    with open("sample.txt", "r") as file:
        consent = len(file.read().split())
    with open("summary.txt", "w") as summ:
        summ.write(f"The file contains {consent} words.")

except:
    print("It brek")