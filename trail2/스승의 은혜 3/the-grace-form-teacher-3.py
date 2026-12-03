N, B = map(int, input().split())
gifts = [tuple(map(int, input().split())) for _ in range(N)]
P = [gift[0] for gift in gifts]
S = [gift[1] for gift in gifts]

ans = 0

for i in range(N) :
    arr = []
    for j in range(N) :

        if j == i :
            arr.append(int(P[j] / 2) + S[j])

        else :
            arr.append(P[j] + S[j])

    arr.sort()

    number = B
    cnt = 0

    for num in arr :
        number -= num

        if number < 0 :
            break

        else :
            cnt += 1

    ans = max(ans, cnt)

print(ans)



