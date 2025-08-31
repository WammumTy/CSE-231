positions = {
    1: "apple",
    2: "banana",
    3: "apple",
    4: "banana"
}

swap_positions = {}

for num, item in positions.items():
    if item in swap_positions:
        swap_positions[item] += f", {num}"
    else:
        swap_positions[item] = f"{num}"

print(swap_positions)