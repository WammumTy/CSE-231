def openfile(filename):
    keyword = input("Input a word:").lower()
    file = open(filename,"r")
    lines = file.readlines()
    found = False
    for i in range(len(lines)):
        line_words = lines[i].strip().lower().strip(".,!?\"'").split()
        if keyword in line_words:
            print(lines[i].strip())
            found = True
    if not found:
        print("No results found")

    
openfile("sample.txt")
