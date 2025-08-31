wm = "Welcome to the Palindrome Checker! 🎉\nEnter words or phrases, and I'll check if they are palindromes.\nType 'exit' to stop."
mu = "1. Check a palindrome\n2. View longest streak\n3. Exit"
pdl = []
pdc = 0
st = 0
ls = 0

def clean_text(s):
    user_clean = ""
    for u in s:
        if u.isalpha():
            user_clean += u
        else: continue
    return user_clean

def is_palindrome(c):
    user_reversed = ""
    for i in c:
        user_reversed = i + user_reversed

    if user_reversed == c:
        return True
    else:
        return False


print(wm)
print(mu)

while True:
    act = input("Choose an option: ")
    if act in ["1", "2", "3"]:
        if act == "1":
            user = input("Enter a word: ").lower()      
            if is_palindrome(clean_text(user)):
                st += 1
                pdc += 1
                print(f"It is a palindrome! 🔥 Streak: {st}")
                pdl.append(user)
                if st > ls:
                    ls = st
            else:
                st = 0
                print("It is NOT a palindrome. Streak Reset")

        if act == "2":
            print(f"Your longest streak was {ls}")

        if act == "3":
            print(f"You found {pdc} palindromes:{pdl}.\nYour longest streak was {ls} Goodbye!")
            break
    else:
        print("Invalid option! Please choose 1, 2, or 3.")

