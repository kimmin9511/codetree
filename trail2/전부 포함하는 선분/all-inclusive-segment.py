n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

solve = []

for i in range(n) :
    a, b = [], []

    for j in range(n) :
        if i == j :
            continue

        a.append(segments[j][0])
        b.append(segments[j][1])

    solve.append(max(b) - min(a))

print(min(solve))