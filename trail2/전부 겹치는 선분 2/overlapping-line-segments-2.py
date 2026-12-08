n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]
x1 = [seg[0] for seg in segments]
x2 = [seg[1] for seg in segments]

for i in range(n) :
    arr = [0] * 101

    for j in range(n) :
        if i == j :
            continue

        for k in range(x1[j], x2[j] + 1) :
            arr[k] += 1

    torf = False
    for num in arr :
        if num == n-1 :
            torf = True

    if torf :
        break

if torf :
    print("Yes")

else :
    print("No")



                