n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x, y = zip(*points)
x, y = list(x), list(y)

ans = 0

for i in range(11) :
    for j in range(11) :
        for k in range(11) :

            solve = True
            for num in range(n) :
                t1, t2 = x[num], y[num]

                if t1 == i or t1 == j or t1 == k :
                    continue

                solve = False

            if solve :
                ans = 1

            solve = True
            for num in range(n) :
                t1, t2 = x[num], y[num]

                if t1 == i or t1 == j or t2 == k :
                    continue

                solve = False

            if solve :
                ans = 1

            solve = True
            for num in range(n) :
                t1, t2 = x[num], y[num]

                if t1 == i or t2 == j or t2 == k :
                    continue

                solve = False

            if solve :
                ans = 1

            solve = True
            for num in range(n) :
                t1, t2 = x[num], y[num]

                if t2 == i or t2 == j or t2 == k :
                    continue

                solve = False

            if solve :
                ans = 1

print(ans)