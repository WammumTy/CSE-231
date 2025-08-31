def mutate_lst(lst, indx, val):
    lst[indx] = val
    return lst

def remove_indx(lst, indx):
    return lst.pop(indx)

def reverse_lst(lst , indx):
    return lst[::-1]

# FREEZE CODE BEGIN
def main():
    #DO NOT MODIFY THIS FUNCTION
    user_list = input("Enter values in list separated by commas: \n")
    user_list = user_list.split(",")
    user_list = [int(i) for i in user_list]
    print(user_list)
    print("Menu: ")
    print("mutate list(m), remove (r), reverse_list (R)")
    user_choice = input("Enter choice (m,r,R): \n")
    if user_choice == 'm':
        index_num, v = input("\n").split(",")
        index_num = int(index_num)
        v = int(v)
        mutate_lst(user_list, index_num, v)
        print(user_list)
    elif user_choice == 'r':
        index_num = int(input("\n"))
        remove_indx(user_list, index_num)
        print(user_list)
    elif user_choice == 'R':
        new_list = reverse_lst(user_list)
        print(new_list)
main()

# FREEZE CODE END
