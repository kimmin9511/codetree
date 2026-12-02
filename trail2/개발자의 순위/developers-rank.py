k, n = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(k)]

ans = 0

for i in range(1, n+1) :
    for j in range(1, n+1) :
        if j == i :
            continue

        cnt = 0

        for row in arr :
            if row.index(i) < row.index(j) :
                cnt += 1

        if cnt == k :
            ans += 1

print(ans)



        