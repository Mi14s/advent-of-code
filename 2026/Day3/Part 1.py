from pathlib import Path




HERE = Path(__file__).parent
with open(HERE / "untitled-2.txt") as f:
    map1 = f.read()
    map1 = map1.split("\n")
    map2 = {}
    x = 0
    y = 0
    for a in map1:
        for b in a:
            map2[(x, y)] = b
            x += 1
        y += 1
        x = 0
square = []
for x, y in map2:
    if map2[x, y] == "#":
        for x1, y1 in map2:
            if y1 == y and map2[x1, y1] == "#" and x1 > x:
                distance = x1 - x
                try:
                    if map2[(x, y+distance)] == "#" and map2[(x1, y1+distance)] == "#":
                        square.append("Top left:" + str(x) + "+" + str(y) + " Bottom Right: " + str(x1) + "+" + str(y1) + "    Squares: " + str(len(set(square))+1))
                except KeyError:
                    pass
for i in square:
    print(i)
print(len(set(square)))
