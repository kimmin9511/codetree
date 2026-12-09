N = int(input())
pigeon = []
position = []
for _ in range(N):
    p, pos = map(int, input().split())
    pigeon.append(p)
    position.append(pos)

cnt = 0

for i in range(N) :
    for j in range(i+1, N) :
        if pigeon[i] == pigeon[j] :
            num = position[i]

            if num != position[j] :
                cnt += 1
            
            break
            
print(cnt)
            

