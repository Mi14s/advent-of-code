
with open(r"C:\Users\Miles\OneDrive\Documents\day6-input.txt") as f:
    lines = f.read().splitlines()
    print(lines)
known = {}
while len(known) < 234:
    for line in lines:
        if "at" in line:
            newline = ""
            name = ""
            for char in line:
                if char in "+-0123456789,":
                    newline += char
            for char in line:
                if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    name += char
            known[name] = newline.split(",")
            print(str(len(known))+ " / " + str(len(lines)))        
    for line in lines:
        if "from" in line:
            newline = ""
            points = ""
            for char in line:
                if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ ":
                    points += char
            points = points.split( )
            newpoints = []
            for point in points:
                if point != "":
                    newpoints.append(point)
            if newpoints[1] in known:
                for char in line:
                    if char in "+-0123456789,":
                        newline += char
                newline = newline.split(",")
                newx = int(newline[0]) + int(known[newpoints[1]][0])
                newy = int(newline[1]) + int(known[newpoints[1]][1])
                cords = [newx, newy]
                known[newpoints[0]] = cords
                print(str(len(known))+ " / " + str(len(lines)))        
    for line in lines:
        if "between" in line:
            newline = ""
            points = ""
            for char in line:
                if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ ":
                    points += char
            points = points.split( )
            newpoints = []
            for point in points:
                if point != "":
                    newpoints.append(point)
            if newpoints[1] in known and newpoints[2] in known:
                newline = newline.split(",")
                newx = (int(known[newpoints[1]][0]) + int(known[newpoints[2]][0])) // 2
                newy = (int(known[newpoints[1]][1]) + int(known[newpoints[2]][1])) // 2
                cords = [newx, newy]
                known[newpoints[0]] = cords
                print(str(len(known))+ " / " + str(len(lines)))        
result = str(known["SHOVEL"])
result = result.replace(" ", "")
result = result.replace("]", "")
result = result.replace("[", "")
print("The answer to part 1 is: " + result)
