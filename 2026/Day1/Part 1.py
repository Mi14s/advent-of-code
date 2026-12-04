import statistics
with open("numbers.txt") as f:
    a = ""
    for i in f.read():
        a = a + i
    a = a.split("\n")
    a = sorted(a)
    st = statistics.mode(a)
    for i in a:
        if i == st:
            a.remove(i)
    print(st)
    nd = statistics.mode(a)
    for i in a:
        if i == nd:
            a.remove(i)
    print(nd)
    rd = statistics.mode(a)
    for i in a:
        if i == rd:
            a.remove(i)
    print(rd)
    b = int(st)*int(nd)*int(rd)
    print(b)
