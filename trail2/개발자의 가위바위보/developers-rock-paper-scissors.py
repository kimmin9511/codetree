N = int(input())
moves = [tuple(map(int, input().split())) for _ in range(N)]
a, b = zip(*moves)
a, b = list(a), list(b)

arr = [(3,2,1), (3,1,2), (1,2,3), (2,1,3)]

solve = []

for i in range(4) :
    r, s, p = arr[i]

    x, y = [], []
    for j in range(N) :
        if a[j] == r :
            x.append('r')

        elif a[j] == s :
            x.append('s')

        else :
            x.append('p')

        if b[j] == r :
            y.append('r')

        elif b[j] == s :
            y.append('s')

        else :
            y.append('p')

    cnt = 0
    for k in range(N) :
        if x[k] == 'r' and y[k] == 's' :
            cnt += 1

        elif x[k] == 's' and y[k] == 'p' :
            cnt += 1

        elif x[k] == 'p' and y[k] == 'r' :
            cnt += 1

        else :
            continue

    solve.append(cnt)

print(max(solve))