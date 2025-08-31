products = [('apple', 1.1), ('banana', 0.55), ('carrot', 0.275)]

def find_most_expensive(lst):
    most_exp = max(lst, key=lambda x: x[1])
    return most_exp[0]

name = find_most_expensive(products)
print(name)
