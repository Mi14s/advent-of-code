# easiest so far for sure!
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
