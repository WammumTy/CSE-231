# WRITE YOUR FUNCTION HERE
def make_counter(start=0):
    """
    Returns a counter function that retains its own state.

    >>> c = make_counter()
    >>> c()
    1
    >>> c(3)
    4
    """
    # ── YOUR CODE ──
    if start < 0: 
        start = 0
    def count(step = 1):
        nonlocal start 
        if step > 0:
            start += step
        return start
    return count


# FREEZE CODE BEGIN
def main():
    c1 = make_counter()
    print(c1())           # 1
    print(c1(2))          # 3

    c2 = make_counter(5)
    print(c2())           # 6
    print(c1())           # 4
    print(c2(0))          # 6  (no change; step=0)

if __name__ == "__main__":
    main()
# FREEZE CODE END
