n = int(input())
moves = [tuple(map(int, input().split())) for _ in range(n)]
a, b, c = zip(*moves)
a, b, c = list(a), list(b), list(c)

ans = 0

for i in range(n) :
    arr = []
    for j in range(n) :
        if j == i :
            arr.append('O')

        else :
            arr.append('X')

    cnt = 0

    for k in range(n) :
        num = arr[a[k]-1]
        arr[a[k]-1] = arr[b[k]-1]
        arr[b[k]-1] = num

        if arr[c[k]-1] == 'O' :
            cnt += 1

    ans = max(ans, cnt)
    
print(ans)

