n, m = map(int, input().split())
pairs = [tuple(map(int, input().split())) for _ in range(m)]

ans = 0

for x1, x2 in pairs :
    cnt = 0
    
    for i in range(m) :
        if (x1, x2) == pairs[i] or (x2, x1) == pairs[i] :
            cnt += 1

    ans = max(ans, cnt)

print(ans)