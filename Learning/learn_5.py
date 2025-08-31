user = input(":~ Enter a sentence ~:")
act = int(input(":~ Choose an option (1) Capitalize (2) Title Case (3) Swap Case ~:"))

if act == 1:
    formatuser =user.capitalize()
elif act == 2:
    formatuser =user.title()
elif act == 3:
    formatuser =user.swapcase()

print(f"Formatted Text: {formatuser}")

inx = 0
for ch in user.lower():
    if ch == "e":
        inx += 1

print(f"e' Count: {inx}")

if user.startswith(" "):
    usertrimmed = user[1:]
elif user.endswith(" "):
    usertrimmed = user[:-1]
elif user.startswith(" ") and user.endswith(" "):
    usertrimmed = user[1:-1]

print(f"Trimmed Sentance: {usertrimmed}")

userreplace = usertrimmed.replace(" ", "_")

print(f"Replaced Spaces: {userreplace}")

usertrimmed = usertrimmed.lower()
startswith = False
endswith = False

if usertrimmed.startswith("the"):
    startswith = True
if usertrimmed.endswith("end"):
    endswith = True

print(f"Starts with 'The': {startswith}")
print(f"Ends with 'end': {endswith}")

