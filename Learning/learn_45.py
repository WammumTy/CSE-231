def openfile(filename):
    file = open(filename, "r")
    content = file.readlines()
    file.close()
    splt = {}
    for line in content:
        splt[line.strip().split(", ")[0]] = (line.strip().split(", ")[1])
    return splt

def main():
    file = openfile("capitals.txt")
    inp = input("Enter a country: ").capitalize()
    if inp not in file:
        print("Capital not found")
    else:
        print(f"Capital: {file[inp]}")

if __name__ == "__main__":
    main()