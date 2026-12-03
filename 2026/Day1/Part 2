Import statistics
with open("numbers2.txt") as f:
    a = ""
    for i in f.read():
        a = a + i
    a = a.split("\n")
    for i in a:
        for g in i:
            if g not in "0123456789":
                a.remove(i)
           
    while len(set(a)) > 3:
        st = statistics.mode(a)
        for i in a.copy():
            if i == st:
                a.remove(i)
    for i in a:
        print(i)
    print("done")
    b = 1
    a = set(a)
    for i in a:
        b = b * int(i)
        print(b)
    print(b)

