txt = ""
try:
    with open("quotes.txt", "r") as file:
        for ch in file.read().strip():
            if ch.lower() in "aeiou":
                txt += ch.lower()
            else:
                continue
    with open("vowels.txt", "w") as vow:
        vow.write(txt)
except:
    print("It brek")