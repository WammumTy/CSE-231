filenam = input("Enter file name:")

file = open(filenam,"r")
consent = file.read().strip().replace(" ", "")
file.close()

print(consent)