n = int(input())
a = list(map(int, input().split()))

a.sort()

ans = 0

for k in range(min(a)+1, max(a)) :
    cnt = 0
    for i in range(n) :
        for j in range(i+1, n) :

            if abs(a[j] - k) == abs(a[i] - k) :
                cnt += 1

    ans = max(ans, cnt)

print(ans)