finder = input("Word: ").lower().strip()
try:
    with open("quotes.txt", "r") as file:
        content = file.read().lower().count(finder)
    print(f"The word '{finder}' appears {content} times")

except:
    print("Brek")

