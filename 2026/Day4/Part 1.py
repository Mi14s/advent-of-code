from pathlib import Path
import random
from itertools import product
def find_key(route):
        list1 = []
        for i in route:
            list1.append(i)
        char = "roygbv"
        for length in range(1, 4000):
            count = 0
            print("not in " + str(length) + "  (" + str(6**length-1) + " Numbers)")
            for a in product(char, repeat=length):
                count += 1
                a = list(a)
                result = True
                for i in range(len(list1)):
                    if a[i % length] != list1[i] and list1[i] != "?":
                        result = False
                        break
                if result == True:
                    return(len(a))
HERE = Path(__file__).parent
with open(HERE / "untitled-2.txt") as f:
    route = f.read().splitlines()
    counter = 0
    for i in route:
        a = find_key(i)
        print(a)
        counter += a
        print(counter)
