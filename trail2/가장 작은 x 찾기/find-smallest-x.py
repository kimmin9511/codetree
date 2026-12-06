n = int(input())
ranges = [tuple(map(int, input().split())) for _ in range(n)]
a, b = zip(*ranges)
a, b = list(a), list(b)

arr = []

for x in range(10000) :
    num = x
    cnt = 0

    for i in range(n) :
        x *= 2

        if a[i] <= x <= b[i] :
            cnt += 1

    if cnt == n :
        arr.append(num)

print(min(arr))
