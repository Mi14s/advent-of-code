with open(r"C:\Users\Miles\OneDrive\Documents\day6-input.txt") as f:
    lines = f.read().splitlines()
    print(lines)
known = {}
for i in range(100):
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

    for line1 in lines:
        point = ""
        for char in line1:
            if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ, ":
                point += char
        point = point.split(",")
        if len(point) == 2:
            if point[0] not in known or point[1] not in known:
                if point[0] not in known:
                    known1 = 1
                    unknown = 0
                else:
                    known1 = 0
                    unknown = 1
                for line2 in lines:
                    point2 = ""
                    for char in line2:
                        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ, ":
                            point2 += char
                    point2 = point2.split(",")
                    if len(point2) == 2:
                        for a in range(len(point)):
                            point[a] = point[a].replace(" ", "")
                        for a in range(len(point2)):
                            point2[a] = point2[a].replace(" ", "")
                        if point[known1] == point2[known1]:
                            if point2[unknown] in known:
                                known[point[unknown]] = known[point2[unknown]]

correct = "no"
while correct == "yes":
    result = str(known["SHOVEL"])
    result = result.replace(" ", "")
    result = result.replace("]", "")
    result = result.replace("[", "")
    print("The answer to part 1 is: " + result)

    # part 2
    while "X" not in known:
        for line1 in lines:
            point = ""
            for char in line1:
                if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ ":
                    point += char
            point = point.split(",")
            if len(point) == 2:
                if point[0] not in known or point[1] not in known:
                    if point[0] not in known:
                        known = 1
                        unknown = 0
                    else:
                        known = 0
                        unknown = 1
                    for line2 in lines:
                        point2 = ""
                        for char in line2:
                            if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ ":
                                point2 += char
                        point2 = point2.split(",")

                        if point[known] == point2[known]:
                            known[point[unknown]] = point2[unknown]
                            print("Found 1")

    print(known["x"])



# First attempt which didnt work but i felt like leaving in:
#
#    for line in lines:
#        if "from X" in line:
#            froms = (line)
#    print(froms)
#    othervalueforx = ""
#    for char in froms:
#        if char in "ABCDEFGHIJKLMNOPQRSTUVWYZ ":
#            othervalueforx += char
#        x = known[othervalueforx][0]
#        y = known[othervalueforx][1]
#        for char in line:
#            if char in "+-0123456789,":
#                newline += char
#        newline = newline.split(",")
#        correctx = x - int(newline[0])
#        correcty = y - int(newline[1])
#    print("The answer to part 1 is: " + str(x) + "," + str(y))
