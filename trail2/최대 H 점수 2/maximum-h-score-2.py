N, L = map(int, input().split())
a = list(map(int, input().split()))

arr = []

for num in range(0, N+1) :

    if L == 0 :
        cnt = 0

        for i in range(N) :
            if a[i] >= num :
                cnt += 1

        if cnt >= num :
            arr.append(num)

    else :
        cnt = 0
        cnt_L = 0

        for i in range(N) :
            if a[i] >= num :
                cnt += 1

            elif num - a[i] == 1 :
                cnt += 1
                cnt_L += 1

        if cnt_L <= L and cnt >= num :
            arr.append(num)

print(max(arr))