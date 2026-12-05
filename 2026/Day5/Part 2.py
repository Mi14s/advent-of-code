# DISCLAMER: THIS CODE ONLY WORKS FOR MY INPUT, You can edit the functions to perform your 9 buttons if you want to use this solution! 
# This is my first time coding with breadth first search so I know its probably fairly unoptimised
def octal(n):
    a = oct(n)
    return int(a[2:])

def change19(n):
    temp = ""
    for i in str(n):
        if i == "1":
            temp += "9"
        else:
            temp += i
    return int(temp)

def add9(n):
    return int(str(n)+"9")

def div3(n):
    return (n // 3)

def change05(n):
    temp = ""
    for i in str(n):
        if i == "0":
            temp += "5"
        else:
            temp += i
    return int(temp)
def times9(n):
    return (n * 9)

def bksp(n):
    if n < 10:
        return 0
    return int((str(n))[:-1])

def times7(n):
    return n * 7

def add4(n):
    return int(str(n)+"4")


numbers = []
funcs = ["add4", "times7", "times9", "bksp", "change05", "div3", "add9", "change19", "octal"]

n = [0]
listofnumbers = []
newlist = []
while True:
    for i in n:
        if add4(i) < 10000:
            newlist.append(add4(i))
        if times7(i) < 10000:
            newlist.append(times7(i))
        if times9(i) < 10000:
            newlist.append(times9(i))
        if bksp(i) < 10000:
            newlist.append(bksp(i))
        if change05(i) < 10000:
            newlist.append(change05(i))
        if div3(i) < 10000:
            newlist.append(div3(i))
        if add9(i) < 10000:
            newlist.append(add9(i))
        if change19(i) < 10000:
            newlist.append(change19(i))
        if octal(i) < 10000:
            newlist.append(octal(i))
    n = []
    for i in newlist:
        if i not in listofnumbers:
            listofnumbers.append(i)
            n.append(i)
    print("There are " + str(len(newlist)) + " numbers being tested")
    newlist = []
    if n == []:
        break
print("The result has " + str(len(listofnumbers)) + " numbers")
print("The final result is: " + str(sum(listofnumbers)))
