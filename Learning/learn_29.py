clean = []
try:
    with open("quotes.txt", "r") as file:
        consent = file.read().split()
    for word in consent:
        cleaned = word.strip(".,!?\"'").lower()
        if cleaned not in clean:
            clean.append(cleaned)
    clean.sort()
    print(len(clean))
    print(clean)
        
except:
    print("broke")