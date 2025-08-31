file = open("quotes.txt", "r")
consent = file.read().strip().lower().split()
file.close()

find = input("Find this word: ").lower()

cnt = consent.count(find)

print(f"The word {find} appears {cnt} times")