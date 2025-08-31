# Step 1: Get user input
sentence = input(":~ Enter a sentence ~: ").lower()

# Step 2: Create a word frequency dictionary
words = sentence.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1  # Counting words

# Step 3: Reverse the dictionary (swap keys & values)
reversed_dict = {}

for word, count in word_count.items():
    if count not in reversed_dict:
        reversed_dict[count] = word  # Store first word with this count
    else:
        reversed_dict[count] += ", " + word  # Append words with the same count

# Step 4: Print the reversed dictionary
print("\nReversed dictionary:")
for count, words in reversed_dict.items():
    print(f"{count}: {words}")
