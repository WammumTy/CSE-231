dic = {}
try:
    with open("sample.txt", "r") as file:
        content = file.read().split()
        for word in content:
            word = word.strip(".,!?()[]{}'\"")
            dic[word] = dic.get(word, 0) + 1

except:
    print("Invalid File")


print(dic)