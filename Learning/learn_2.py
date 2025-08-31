user = input(":~ Enter a string ~:")

underuser = user.replace(" ","_")
vowels = "AEIOUaeiou"
num_cons = 0
num_vowels = 0
moduser = ""

for ch in underuser:
    if ch in vowels:
        num_vowels += 1
    elif ch.isalpha():
        moduser += ch
        num_cons += 1


print(f"Original: {user}\nModified: {moduser}\nNumber of vowels: {num_vowels}\nNumber of consonants: {num_cons}")