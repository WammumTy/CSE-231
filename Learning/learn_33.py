nums = [2,4,6]

def add_one_in_place(lst):
    for i in range(len(lst)):
        lst[i] += 1


def add_one_copy(lst):
    new_list = lst.copy()
    for i in range(len(new_list)):
        new_list[i] += 1
    return new_list