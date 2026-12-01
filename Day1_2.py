file = open("input1.txt", "r")

T = []

for line in file:
    T.append(int(line.strip()))

file.close()

n = max(T)

count = [[0, i] for i in range(n+1)]

for num in T:
    count[num][0]+=1

count.sort()

while count[0][0]==0:
    count.pop(0)

print(count)

res = count[0][1]*count[1][1]*count[2][1]
print(res)