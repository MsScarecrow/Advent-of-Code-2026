file = open("input2.txt", "r")

for line in file:
    T = line.strip()

file.close()

X = [0 for _ in range(len(T))]

res = 0
current = 0
modulo = 0
nextRow = False

nextRow = False

for i in range(len(T)):
    match T[i]:
        case "r":
            X[i]=0;
        case "o":
            X[i]=1;
        case "y":
            X[i]=2;
        case "g":
            X[i]=3;
        case "b":
            X[i]=4;
        case "v":
            X[i]=5;

countR = 0
X.sort()
idx = 0
while X[0]==0:
    X.pop(0)
    countR+=1
    idx+=1

res = 6*countR

X.sort(reverse = True)


for modulo in X:

    if modulo<=current:
        nextRow = True        
        modulo+=6
    else:
        nextRow = False

    res += (modulo-current)
    current = modulo
    if nextRow:
        current -= 6
        

print(res)