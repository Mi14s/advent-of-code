def find_answer(start):
    seen = [start]
    current = [start]
    rounds = 0
    while True:
        rounds += 1
        new = []
        for light in current:
            for nb in neighbours[light]:
                if nb not in seen:
                    if allnums[nb] < 4:
                        return rounds
                    seen.append(nb)
                    new.append(nb)
        current = new

with open(r"C:\Users\Miles\OneDrive\Documents\day6-input.txt") as f:
    lines = f.read().splitlines()
rules = {}
fullrules = []
print(lines)
for line in lines:
    line = line.split("-")
    rules[line[0]] = line[1]
print(rules)
for a, b in rules.items():
    b = b.split(",")
    for i in b:
        fullrules.append((a, i))
for i in fullrules:
    print(i)
allnums = {}
for i in fullrules:
    for a in i:
        if a not in allnums:
            allnums[a] = 1
        else:
            allnums[a] += 1
neighbours = {}
print(allnums)
for a, b in fullrules:
    if a in neighbours:
        neighbours[a].append(b)
    else:
        neighbours[a] = [b]
        
    if b in neighbours:
        neighbours[b].append(a)
    else:
        neighbours[b] = [a]
allans = {}
for i in allnums:
    allans[find_answer(i)] = i

print(allans[20])
