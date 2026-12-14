arr = list(map(int, input().split()))

arr.sort()

a, b = arr[0], arr[1]

for i in range(2, 15) :
    if arr[i] > a + b :
        continue

    c = arr[i]

    d = arr[-1] - a - b - c

    if a <= b and b <= c and c <= d :
        print(a, b, c, d)
        break

    