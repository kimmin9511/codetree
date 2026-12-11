a = list(map(int, input().split()))

cnt = 0

if a[1] - a[0] == 1 and a[2] - a[1] == 1 :
    cnt = 0

else :
    if a[1] - a[0] >= a[2] - a[1] :
        cnt = a[1] - a[0] - 1

    elif a[1] - a[0] < a[2] - a[1] :
        cnt = a[2] - a[1] - 1

print(cnt)