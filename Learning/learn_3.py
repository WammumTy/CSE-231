user = input(":~ Enter a string ~:").lower()

alphach = ""
for ch in user:
    if ch.isalpha():
        alphach += ch

unique_let = ""
frequency_uni = 0
frequent_let = ""
frequency = 1

for letter in alphach:
    if letter in unique_let:
        continue

    unique_let += letter
    frequency_uni += 1

    count = alphach.count(letter)
    if count > frequency:
        frequent_let = letter
        frequency = count
    elif count == frequency:
        frequent_let += letter


print(f"Most common letter(s): {frequent_let} (appears {frequency} times)")
print(f"Unique letters count: {frequency_uni}")