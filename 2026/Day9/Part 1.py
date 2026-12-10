with open(r"C:\Users\Miles\OneDrive\Documents\day6-input.txt") as f:
    lines = f.read().splitlines()
count = 0
grid = {}
for row in lines:
    fullchar = []
    for char in row:
        fullchar.append(char)
    grid[count] = fullchar
    count += 1
changes = 0
for this_does_not_matter_so_im_going_to_add_this_really_long_name_so_it_looks_like_my_code_is_complicated_and_cool in range(100):
    for y in range(len(grid)):
        for x in range(len(lines[0])):
            subject = grid[y][x]
            if subject == ".":
                skipup = False
                skipdown = False
                skipleft = False
                skipright = False
                if y == 0:
                    up = -1
                    skipup = True
                if y == len(grid) -1:
                    down = -1
                    skipdown = True
                if x == 0:
                    left = -1
                    skipleft = True
                if x == len(lines[0])-1:
                    right = -1
                    skipright = True
                if not skipup:
                    upitem = grid[y-1][x]
                if not skipdown:  
                    downitem = grid[y+1][x]
                if not skipleft: 
                    leftitem = grid[y][x-1]
                if not skipright:  
                    rightitem = grid[y][x+1]
                if not skipup:
                    if upitem == "#" or upitem == "L" or upitem == "J" or upitem == "-":
                        up = -1
                    if upitem == ".":
                        up = 0
                    if upitem == "F" or upitem == "7" or upitem == "|":
                        up = 1
                if not skipdown:     
                    if downitem == "#" or downitem == "F" or downitem == "7" or downitem == "-":
                        down = -1
                    if downitem == ".":
                        down = 0
                    if downitem == "J" or downitem == "L" or downitem == "|":
                        down = 1
                        
                if not skipleft:        
                    if leftitem == "#" or leftitem == "7" or leftitem == "J" or leftitem == "|":
                        left = -1
                    if leftitem == ".":
                        left = 0
                    if leftitem == "F" or leftitem == "L" or leftitem == "-":
                        left = 1
                if not skipright:        
                    if rightitem == "#" or rightitem == "L" or rightitem == "F" or rightitem == "|":
                        right = -1
                    if rightitem == ".":
                        right = 0
                    if rightitem == "J" or rightitem == "7" or rightitem == "-":
                        right = 1
                #1 = must -1 = cant 0 = unknown
                checkpossible = 0
                if up == 1:
                    checkpossible += 1
                if down == 1:
                    checkpossible += 1
                if right == 1:
                    checkpossible += 1
                if left == 1:
                    checkpossible += 1
                
                
                checkpossible2 = 0
                if up == -1:
                    checkpossible2 += 1
                if down == -1:
                    checkpossible2 += 1
                if right == -1:
                    checkpossible2 += 1
                if left == -1:
                    checkpossible2 += 1
                
                if checkpossible > 1 or checkpossible2 > 1:
                    if up == 1:
                        if right == 1:
                            grid[y][x] = "L"
                        elif down == 1:
                            grid[y][x] = "|"
                        elif left == 1:
                            grid[y][x] = "J"
                    if down == 1:
                        if right == 1:
                            grid[y][x] = "F"
                        elif left == 1:
                            grid[y][x] = "7"
                    if right == 1:
                        if left == 1:
                            grid[y][x] = "-"

                    if up == -1:
                        if right == -1:
                            grid[y][x] = "7"
                        elif down == -1:
                            grid[y][x] = "-"
                        elif left == -1:
                            grid[y][x] = "F"
                    if down == -1:
                        if right == -1:
                            grid[y][x] = "J"
                        elif left == -1:
                            grid[y][x] = "L"
                    if right == -1:
                        if left == -1:
                            grid[y][x] = "|"

finaltime = 0
for y in range(len(grid)):
    for x in range(len(lines[0])):
        subject = grid[y][x]
        if subject == "|":
            base=2
        if subject == "-":
            base=3
        if subject == "F":
            base=5
        if subject == "7":
            base=7
        if subject == "L":
            base=11
        if subject == "J":
            base=13
        if subject == "." or subject == "#":
            continue
        multi = 1+y+x*1000
        finaltime += base*multi

print(finaltime)
#| takes 2 microseconds to print.
#- takes 3 microseconds to print.
#F takes 5 microseconds to print.
#7 takes 7 microseconds to print.
#L takes 11 microseconds to print.
#J takes 13 microseconds to print.
