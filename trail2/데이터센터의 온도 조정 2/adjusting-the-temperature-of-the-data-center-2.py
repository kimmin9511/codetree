N, C, G, H = map(int, input().split())
ranges = [tuple(map(int, input().split())) for _ in range(N)]

ans = 0
min_cel = 1001
max_cel = -1

for i in range(N) :
    min_cel = min(min_cel, ranges[i][0])
    max_cel = max(max_cel, ranges[i][1])

for num in range(-1, 1002) :
    solve = 0
    for k in range(N) :
        if num < min_cel :
            solve += C

        elif num > max_cel :
            solve += H

        else :

            if num < ranges[k][0] :
                solve += C

            elif num >= ranges[k][0] and num <= ranges[k][1] :
                solve += G

            elif num > ranges[k][1] :
                solve += H

    ans = max(ans, solve)

print(ans)





