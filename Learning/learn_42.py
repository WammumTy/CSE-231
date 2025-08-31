def return_list(str):
    if "," in str:
        return str.split(",")
    if " " in str:
        return str.split(" ")
    else:
        return str.split()

# FREEZE CODE BEGIN
def main():
    #DO NOT MODIFY THIS FUNCTION
    the_string = input("Enter the string: \n")
    result = return_list(the_string)
    print(result)
    
main()
# FREEZE CODE END
