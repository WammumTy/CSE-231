act = input(":~ Enter filename ~: ")

try:
    with open(act, "r") as file:
        wordcount = 0
        word = input(":~ Enter the word to count ~:").lower()
        for line in file:
            wordcount += line.lower().count(word)
        print("The word", word, "appears", wordcount,"times.")
except:
    print("File not found.")
    exit()

