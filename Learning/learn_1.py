user = input("Enter a sentance: ")

user_clean = ""
for i in user:
    if i.isalpha():
        user_clean += i

act = input("Extract (v)owels, (c)onsonants, or (b)oth: ")
act = act.lower()

user_extracted = ""
vowels = "AEIOUaeiou"
if act == "v":
    for i in user_clean:
        if i in vowels:
            user_extracted += i
    if user_extracted == "":
        print("No vowels found! Try again.")
        exit()
if act == "c":
    for i in user_clean:
        if i not in vowels:
            user_extracted +=i
    if user_extracted == "":
        print("No consonants found! Try again.")
        exit()
if act == "b":
    user_extracted = user_clean
    
fw_bw = input("Choose extraction direction (f)orward or (b)ackward: ").lower()
step = abs(int(input("Enter step value: ")))
if fw_bw == "b":
    step = -step

start_i = input("Enter starting indices (seperate with spaces): ")
start_list = start_i.split()
start_is = []
for num in start_list:
    start_is.append(int(num))

for index in start_is:
    if index > len(user_extracted) - 1:
        print(f"Invalid start index {index}. Try again.")
        exit()

for index in start_is:
    print(f"Hidden Message: {user_extracted[index::step]}")




