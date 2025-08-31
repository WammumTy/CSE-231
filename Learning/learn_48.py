dic = {}
filename = "score.txt"
file = open(filename, "r")
content = file.readlines()
for line in content:
    clean = line.strip().split(", ")
    num = int(clean[1])
    name = clean[0]
    dic[name] = num

scored = sorted(dic.items(), key=lambda x: x[1], reverse=True)

for i, (name, score) in enumerate(scored, start = 1):
    print(f"{i}. {name} - {score}")
