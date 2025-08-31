# WRITE YOUR FUNCTIONS HERE
def word_counts(filename):
    """
    Return {word: count} from the given file.
    On any I/O error, return {}.
    """
    # ── YOUR CODE ──
    dic = {}
    try:
        file = open(filename).readlines()
        for i, line in enumerate(file):
            if line:
                file[i] = line.strip()
        for item in file:
            if item not in dic:
                dic[item] = 1
            else:
                dic[item] += 1
        return dic
    except:
        return {}



def most_common_word(filename):
    """
    Return (word, count) for the most frequent word in the file.
    On error or empty file: (None, 0).
    """
    # ── YOUR CODE ──

    try:
        data = word_counts(filename)
        high = max(data, key=lambda i: (data[i]))
        return (high, data[high])
    except:
        return (None, 0)



# FREEZE CODE BEGIN
def _visible_tests():
    # Create a tiny sample file for demo purposes
    sample = "demo_words.txt"
    with open(sample, "w", encoding="utf-8") as f:
        f.write("\n".join(["apple", "banana", "apple", "durian", "banana", "apple"]))

    print(word_counts(sample))          # {'apple': 3, 'banana': 2, 'durian': 1}
    print(most_common_word(sample))     # ('apple', 3)

    # Non‑existent file
    print(word_counts("no_such_file.txt"))      # {}
    print(most_common_word("no_such_file.txt")) # (None, 0)

if __name__ == "__main__":
    _visible_tests()
# FREEZE CODE END
