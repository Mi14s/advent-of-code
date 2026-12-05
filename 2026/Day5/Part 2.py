# DISCLAMER: THIS CODE ONLY WORKS FOR MY INPUT, You can edit the functions to perform your 9 buttons if you want to use this solution! 

from itertools import product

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



for i in range(4):
    funcs = ["add4", "times7", "times9", "bksp", "change05", "div3", "add9", "change19", "octal"]
    numbers = []
    for a in product(funcs, repeat=i):
        n = 0
        for func in a:
            if func == "add4":
                n = add4(n)
            if func == "times7":
                n = times7(n)
            if func == "times9":
                n = times9(n)
            if func == "bksp":
                n = bksp(n)
            if func == "change05":
                n = change05(n)
            if func == "div3":
                n = div3(n)
            if func == "add9":
                n = add9(n)
            if func == "change19":
                n = change19(n)
            if func == "octal":
                n = octal(n)
        numbers.append(n)
        
print("The sum of all possible numbers you can reach is " + str(sum(set(numbers))))
