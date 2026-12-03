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
            if map2[x1, y1] == "#" and str(x1)+"+"+str(y1) != str(x)+"+"+str(y):
                xdistance = x1 - x #how far down y should go
                ydistance = y1 - y # how far x should go
                try:
                    if map2[x1-ydistance, y1+xdistance] == "#" and map2[x-ydistance, y+xdistance] == "#":
                        square.append(str(x+ydistance) + "+" + str(y+xdistance) + "   " + str(x1+ydistance) + "+" + str(y1+xdistance) + "   " + str(x) + "+" + str(y) + "   " + str(x1) + "+" + str(y1))
                        print(str(x+ydistance) + "+" + str(y+xdistance) + "   " + str(x1+ydistance) + "+" + str(y1+xdistance) + "   " + str(x) + "+" + str(y) + "   " + str(x1) + "+" + str(y1))
                except KeyError:
                    pass
#for i in square:
    #print(i)
print(int(len(set(square)) / 4))
