# WRITE YOUR FUNCTIONS HERE
def char_counts(text):
    """
    Return a dictionary mapping each non‑space character in `text`
    to the number of times it appears. Case‑sensitive.
    """
    # ── YOUR CODE ──


def most_common_char(text):
    """
    Return (char, count) for the most frequent non‑space character.
    Tie‑breaker: alphabetically first char.
    If no such chars, return (None, 0).
    """
    # ── YOUR CODE ──


def is_palindrome(word):
    """
    Return True if `word` is a palindrome (case‑insensitive),
    False otherwise. Do not use slicing or reversed().
    """
    # ── YOUR CODE ──



# FREEZE CODE BEGIN
def _visible_tests():
    s = "A man a plan a canal Panama!"
    print(char_counts("hello  world"))       # {'h':1,'e':1,'l':3,'o':2,'w':1,'r':1,'d':1}
    print(most_common_char("banana"))        # ('a',3)
    print(most_common_char("     "))         # (None,0)
    print(is_palindrome("RaceCar"))          # True
    print(is_palindrome("python"))           # False

if __name__ == "__main__":
    _visible_tests()
# FREEZE CODE END
