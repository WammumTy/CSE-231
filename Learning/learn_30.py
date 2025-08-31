nums = []
inp = ""
while inp != "done":
    inp = input("Input a num for a list:")
    try:
        num = float(inp)
        nums.append(num)
    except:
        continue


print(len(nums))
print(min(nums))
print(max(nums))
print(sum(nums)/len(nums))