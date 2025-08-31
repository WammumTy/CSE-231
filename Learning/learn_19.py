dict = {}

while True:
    name = input(":~ Enter a name ~: ")
    number = input(":~ Enter a number ~: ")

    if name not in dict:
        dict[name] = number
    
    act = input(":~ Do you want to add more data? (yes/no) ~: ").lower()

    if act != "yes":
        break

dict = list(dict.items())

print("\nFinal List of Tuples:", dict)
