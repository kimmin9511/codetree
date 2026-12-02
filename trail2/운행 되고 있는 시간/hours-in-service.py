n = int(input())
times = [tuple(map(int, input().split())) for _ in range(n)]
a = [t[0] for t in times]
b = [t[1] for t in times]

ans = 0

for i in range(n) :
    arr = [0] * 1001
    cnt = 0
    for j in range(n) :
        if j == i :
            continue

        for k in range(a[j], b[j]) :
            arr[k] += 1
        
    for num in arr :
        if num >= 1 :
            cnt += 1

    ans = max(ans, cnt)

print(ans)
        