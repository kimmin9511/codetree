X, Y = map(int, input().split())

ans = 0

for num in range(X, Y+1) :
    num = str(num)
    arr=[]

    for i in num :
        arr.append(i)

    cnt = 0

    if len(arr) % 2 == 0 :
        for j in range(int(len(arr)/2)) :
            if arr[j] == arr[len(arr)-j-1] :
                cnt += 1

        if cnt * 2 == len(arr) :
            ans += 1

    elif len(arr) % 2 == 1 :
        for j in range(int((len(arr)-1)/2)) :
            if arr[j] == arr[len(arr)-j-1] :
                cnt += 1

        if cnt * 2 + 1 == len(arr) :
            ans += 1

print(ans)