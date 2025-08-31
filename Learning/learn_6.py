user = input(":~ Enter a sentence ~:") 

userreversed = ""

c = len(user)
print (c)
for i, ch in enumerate(user):
    if ch == " ":
        userreversed += user[i+1 : c]
        c = i
        print(i)
        print(c)

print(f"Reversed sentence: {userreversed}")