import math

x = int(input(":~ Enter a positive integer ~:"))

x_sum = sum(i**3 for i in range(1, x + 1)) 

x_sqrt = math.sqrt(x_sum)

print(f"Sum of cubes: {x_sum}")
print(f"Formatted sum: {x_sum:,}")
print(f"Square root (rounded): {x_sqrt:,.2f}")
