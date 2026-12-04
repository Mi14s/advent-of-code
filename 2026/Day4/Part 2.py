from pathlib import Path

def find_key(route):
        list1 = []
        for i in route:
            list1.append(i)
        pins = {}
        for i in range(len(list1)):
             if list1[i] != "?":
                pins[i] = list1[i]
        for i in range(1, len(list1) + 1):
            t = 0
            seen = {}
            for a, b in pins.items():
                r = a % i
                if r in seen and seen[r] != b:
                    t = 1
                    print(str(r) + str(b))
                    break
                seen[r] = b
            if t == 0:
                return i

HERE = Path(__file__).parent
with open(HERE / "untitled-2.txt") as f:
    route = f.read()
    route = route.replace("\n", "")
    counter = 0
    a = find_key(route)
    print(a)
    counter += a
    print("THE ANSWER IS: " + str(counter))
