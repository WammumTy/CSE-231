act = input(":~ Enter filename ~: ")


try:
    with open(act, "r") as file:
        content = file.read()
except:
        print("File not found. Creating a new file.")
        content = ""
    
fileAdd = input(":~ Enter a new line to add ~:")

with open(act, "a") as file:
     file.write(fileAdd, "\n")

with open(act, "r") as file:
     content = file.read()

print("Updated File Content: \n", content)
