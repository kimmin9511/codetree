n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

ans = 0

for i in range(n-2) :
    for j in range(i+1, n-1) :
        for k in range(j+1, n) :

            if x[i] == x[j] :
                if y[i] == y[k] :
                    square = abs(y[i] - y[j]) * abs(x[i]-x[k])

                elif y[j] == y[k] :
                    square = abs(y[i] - y[j]) * abs(x[j]-x[k])

                else :
                    square = 0

            elif x[i] == x[k] :
                if y[i] == y[j] :
                    square = abs(y[i]-y[k]) * abs(x[i]-x[j])

                elif y[k] == y[j] :
                    square = abs(y[i]-y[k]) * abs(x[k]-x[j])

                else :
                    square = 0

            elif x[k] == x[j] :
                if y[k] == y[i] :
                    square = abs(y[j]-y[k]) * abs(x[i]-x[k])
                
                elif y[j] == y[i] :
                    square = abs(y[j]-y[k]) * abs(x[i]-x[j])

                else :
                    square = 0

            else :
                square = 0


            ans = max(ans, square)

print(ans)
