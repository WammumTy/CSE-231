# Predefined dictionary
positions = {
    1: "apple",
    2: "grape",
    3: "cherry"
}

str_mod = ":~ Enter a position to modify ~:"
str_val = ":~ Enter a new value ~:"

mod = int(input(str_mod))
val = input(str_val)

positions[mod] = val

print("Unexpected Error")

print("Updated Dictionary:")