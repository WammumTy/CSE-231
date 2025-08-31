act = input(":~ Enter filename ~: ")

try:
    with open(act, "r") as file:
        content = file.read().lower()
except:
    print("File not found.")
    exit()

word = input(":~ Enter the word to count ~:").lower()

count = content.count(word)

print("The word", word, "appears", count, "times.")
