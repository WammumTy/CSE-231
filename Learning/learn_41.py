inp_lst = []

def new_list_function(lst):
    i = 0
    while i<3:
        for item in lst:
            print(item)
        i += 1

def main():
    while True:
        val = input("Enter value to be added to list:").lower()
        if val.lower() == "exit":
            new_list_function(inp_lst)
            break
        else:
            inp_lst.append(val)

if __name__ == "__main__":
    main()