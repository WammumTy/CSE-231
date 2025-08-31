
try:
    with open("quotes.txt", "r") as file:
        consent = file.read().split()
    with open("longwords.txt", "w") as long:
        for word in consent:
            clean = word.strip(".,!?\"'")
            if len(clean) >= 6:
                long.write(clean + "\n")
            else:
                continue
except:
    print("it broken")

