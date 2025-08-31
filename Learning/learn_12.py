act = input(":~ Enter filename ~: ")

try:
    with open(act, "r") as file:
        content = file.read()
except:
    print("File not found.")
    exit()

lines = content.count("\n") + 1
words = 0
in_word = False
for ch in content:
    if ch.isalpha():
        if not in_word:
            word += 1
            in_word = True
    else:
        in_word= False
characters = content.count()

print("Lines:", lines, "\nWords:", words, "\nCharacters:", characters)
