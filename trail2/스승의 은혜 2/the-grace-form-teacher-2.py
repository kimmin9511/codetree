N, B = map(int, input().split())
P = [int(input()) for _ in range(N)]

ans = 0

for i in range(N) :
    arr = []
    cnt = 0
    number = B
    for j in range(N) :
        if j == i :
            arr.append(int(P[j]/2))

        else :
            arr.append(P[j])

    arr.sort()
    
    for num in arr :
        number -= num
        
        if number < 0 :
            break

        else :
            cnt += 1

    ans = max(ans, cnt)

print(ans)