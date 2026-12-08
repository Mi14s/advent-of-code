seed = "qsjdpkmv"
start = 1457
length = 16
i = 1
while len(seed) < start+length+100:

    placesedited = [i]
    addtoend = seed[i-1:i+i-1]
    reversed = ""
    for a in range(len(addtoend)):
        a += 1
        a = a*-1
        reversed += addtoend[a]
    seed += reversed
    print(addtoend)
    print(reversed)
    i += 1
end = start + length
display = "---------------------"
for i in range(length):
    display += "-"
print(display)
print("The final result is: " + seed[start-1:end-1])
print(display)

#part 2 ig:
final = ""
newinput = 100000000000000
seed = "qsjdpkmv"
start += newinput
length = 16
for a in range(start, (start+length)):
    while a > len(seed):
        print(a)
        length1 = len(seed)
        counter = 0
        while length1 < a:
            counter += 1
            length1 += counter
        steps = counter
        print(str(steps) + " steps")
        distance = length1 - a
        a = steps + distance
    final += seed[a-1]
print(display)
print("The final result is: " + final)
print(display)

