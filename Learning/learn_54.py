secret = 42
def main():
    tries = 0
    while True:
        text = input("Input your guess number:")
        try:
            guess = int(text)
        except ValueError:
            print("❌ Numbers only!")
            continue
        if 1 <= guess <= 100:
            tries += 1
            if guess == secret:
                print(f"Correct! 🎯\nYou found it in {tries} tries.")
        else:
            print("Out of range 1‑100.")

if __name__ == "__main__":
    main()
