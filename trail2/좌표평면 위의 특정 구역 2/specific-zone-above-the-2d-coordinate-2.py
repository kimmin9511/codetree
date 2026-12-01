n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

ans = 40000 * 40000

for i in range(n) :
    x_copy = []
    y_copy = []

    for j in range(n) :
        if i == j :
            continue

        x_copy.append(x[j])
        y_copy.append(y[j])

    x_val = max(x_copy) - min(x_copy)
    y_val = max(y_copy) - min(y_copy)

    val = x_val * y_val

    ans = min(ans, val)

print(ans)


        