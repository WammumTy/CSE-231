file = open("quotes.txt", "r")
splt = file.read().strip().split()
file.close()

dic = {}
for word in splt:
    if word not in dic:
        cnt = splt.count(word)
        dic[word] = cnt

