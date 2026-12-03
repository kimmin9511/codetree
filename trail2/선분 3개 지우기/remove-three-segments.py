n = int(input())
l = []
r = []
for _ in range(n):
    left, right = map(int, input().split())
    l.append(left)
    r.append(right)

ans = 0

for i in range(n) :
    for j in range(i+1, n) :
        for k in range(j+1, n) :
            arr = [0] * 101
            cnt = 0

            for num in range(n) :
                if num == i or num == j or num == k :
                    continue

                for x in range(l[num], r[num]+1) :
                    arr[x] += 1

            for y in arr :
                if y >= 2 :
                    cnt += 1

            if cnt == 0 :
                ans += 1

print(ans)
            



                