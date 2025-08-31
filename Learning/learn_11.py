act = input(":~ Enter filename ~: ")

try:
    with open(act, "r") as file:
        content = file.read()
except:
    print("File not found.")
    exit()

wordfind = input(":~ Enter the word to find ~: ")
wordReplace = input(":~ Enter the replacement word ~: ")

replaced = content.replace(wordfind, wordReplace)

with open(act, "w") as file:
    file.write(replaced)

file.close()
