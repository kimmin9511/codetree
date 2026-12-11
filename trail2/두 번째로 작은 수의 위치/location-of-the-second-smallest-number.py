n = int(input())
a = list(map(int, input().split()))

ans = -1
solve = []
num = 0
cnt = 0

for i in range(n) :
    solve.append(a[i])

solve.sort()

for j in range(1, n) :
    if solve[j] == solve[j-1] :
        solve[j-1] = 0

solve = [x for x in solve if x != 0]

while True :
    if len(solve) == 1 :
        print(ans)
        break

    else :
        num = solve[1]

    for k in range(n) :
        if num == a[k] :
            cnt += 1

    if cnt >= 2 :
        print(ans)
        break

    else :
        ans = a.index(num)
        print(ans+1)
        break