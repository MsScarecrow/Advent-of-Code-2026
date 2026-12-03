file = open("input2_test.txt", "r")

for line in file:
    T = line.strip()

file.close()

current = 0
modulo = 0
res = 0
nextRow = False

for m in T:
    print(m)
    match m:
        case "r":
            modulo = 0
        case "o":
            modulo = 1
        case "y":
            modulo = 2
        case "g":
            modulo = 3
        case "b":
            modulo = 4
        case "v":
            modulo = 5
    

    if modulo<=current:
        nextRow = True        
        modulo+=6
    else:
        nextRow = False

    print("going from ", current, " to ", modulo, "in", modulo-current, " steps")
    
    res += (modulo-current)
    current = modulo
    if nextRow:
        current -= 6
        

print(res)