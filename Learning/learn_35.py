products = [("apple", 1.0), ("banana", 0.5), ("carrot", 0.25)]

def update_prices(lst):
    l = 0
    for i in range(len(lst)):
        name = lst[i][0]
        price = lst[i][1]
        inc = round(price + (price*0.1),3)
        lst[i] = (name, inc)
    


update_prices(products)
print(products)
