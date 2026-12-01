import sys

n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
x = [p[0] for p in points]
y = [p[1] for p in points]

INT_MAX = sys.maxsize
ans = INT_MAX

for i in range(n) :
    for j in range(i+1, n) :
        x_copy = []
        y_copy = []

        x_copy.append(x[i])
        x_copy.append(x[j])

        y_copy.append(y[i])
        y_copy.append(y[j])

        sum_val = abs(x_copy[0] - x_copy[1]) ** 2 + abs(y_copy[0] - y_copy[1]) ** 2

        ans = min(ans, sum_val)

print(ans)


        