class BankAccount:
    def __init__(self, name, balance=0, acc_type = "Checking"):
        if acc_type in ["Checking", "Savings"]:
            self.name = name
            self.balance = balance
            self.__acc_type = acc_type
            history = []
            self._history = history
            self.__acc_num = BankAccount.generate_account_number(name)
        else:
            pass
    def __str__(self):
        return f"Account Number: {self.mask_account()}\nAccount Type: {self.__acc_type}\nBalance: {self.balance}"
    def deposit(self, amt):
        self.balance += amt
        self.log_trasaction(f"Deposited ${amt}")
    def withdraw(self, amt):
        if amt > self.balance:
            print("Broke")
        else:
            self.balance -= amt
            self.log_trasaction(f"Withdrew ${amt}")
    def transfer_to(self, other, amt):
        if amt < self.balance:
            self.balance -= amt
            other.balance += amt
            self.log_trasaction(f"Transfered ${amt} to {other.__acc_num}") 
        else:
            print("Insefient Funds")
    def __eq__(self, other):
        return self.balance == other.balance
    def __lt__(self, other):
        return self.balance < other.balance
    def is_overdrawn(self):
        return self.balance < 0
    def mask_account(self):
        return f"*****{self.__acc_num[-4:]}"
    def log_trasaction(self, mess):
        self._history.append(mess)
    def show_history(self):
        print("Transaction History:")
        if self.history:
            for entry in self.history:
                print("-", entry)
        else:
            print("- N/A")
    @staticmethod
    def generate_account_number(user):
        base = 0
        for char in user:
            base += ord(char)
            base *= 3  # amplify variation
        return str(base)[-10:].zfill(10)

class Item:
    def __init__(self, name, price, category, stock):
        self.name = name
        self.price = price
        self.category = category
        self.stock = stock
    def in_stock(self):
        if self.stock > 0:
            return True
        else:
            return False
    def reduce_stock(self, amt):
        self.stock -= amt
    def __lt__ (self, value):
        return self.price > value.price
    
class Customer:
    def __init__(self, name, bank, cart = [], total = 0):
        self.name = name
        self.bank = bank
        self.cart = cart
        self.total = total
    def buy(self, item):
        if self.bank.balance >= item.price:
            self.bank.balance -= item.price
            self.cart.append(item.name)
        else:
            print("inseffisent funds")
    def show_cart(self):
        for i, name in enumerate(self.cart):
            print(f"Item #{i}: {name}")
    def __str__(self):
        return f"Customer {self.name} has a cart total of {self.total}"
    
class ShopManager:
    def __init__(self):
        self.item = []
        self.customer = []
    def add_item(self,item):
        self.item.append(item)
    def add_customer(self, customer):
        self.customer.append(customer)
    def process_purchase(self, cust_name, item_name):
        if self.item[item_name].in_stock():
            self.item[cust_name].buy(self.item[item_name])
    def show_inventory(self):
        in_stock = []
        for i in self.item:
            if i.in_stock():
                in_stock.append(i)
        print(f"Total list of in stock items: {in_stock}")



# Create a ShopManager instance
shop = ShopManager()

# Create and add some items to inventory
item1 = Item("Laptop", 1000, "Electronics", 5)
item2 = Item("Notebook", 5, "Stationery", 50)
item3 = Item("Water Bottle", 15, "Accessories", 0)  # out of stock

shop.add_item(item1)
shop.add_item(item2)
shop.add_item(item3)

# Show inventory
shop.show_inventory()
# Should print:
# Laptop - $1000 (5 in stock)
# Notebook - $5 (50 in stock)
# Water Bottle - $15 (OUT OF STOCK)

# Add customers
cust1 = Customer("Alice", BankAccount("Alice", 1200))
cust2 = Customer("Bob", BankAccount("Bob", 50))

shop.add_customer(cust1)
shop.add_customer(cust2)

# Customer tries to buy an in-stock item
shop.process_purchase("Alice", "Laptop")
# Should reduce Alice's balance to 200, reduce stock of Laptop to 4
# Should log the transaction in her account and purchase history

# Customer tries to buy item out of stock
shop.process_purchase("Bob", "Water Bottle")
# Should print: "Item is out of stock." (or similar)

# Customer tries to buy an item he can't afford
shop.process_purchase("Bob", "Laptop")
# Should print: "Insufficient funds." (or similar)

# Bob buys a Notebook
shop.process_purchase("Bob", "Notebook")
# Bob's balance goes from 50 to 45
# Notebook stock goes from 50 to 49

# Print Alice's cart
cust1.show_cart()
# Should print: Laptop

# Print Bob’s cart
cust2.show_cart()
# Should print: Notebook

# Show leaderboard
shop.leaderboard()
# Should print:
# 1. Alice - $1000 spent
# 2. Bob - $5 spent
