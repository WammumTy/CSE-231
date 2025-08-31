def openfile(filename):
    openfile = open(filename, "r")
    file = openfile.read().lower()
    openfile.close()
    stp = ""
    for ch in file:
        if ch.isalpha():
            stp += ch
    return stp

def find_frequent():
    dic = {}
    file = openfile("sample.txt")
    for ch in file:
        if ch in dic:
            dic[ch] += 1
        else:
            dic[ch] = 1
    return dic
frequence = find_frequent()
maxlet = max(frequence, key=lambda x: frequence[x])

print(maxlet)



    

