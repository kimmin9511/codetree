X, Y = map(int, input().split())

ans = 0

for num in range(X, Y+1) :
    arr = []
    num = str(num)

    for i in num :
        arr.append(i)
        
    arr.sort()

    torf = True
    cnt = 0

    for k in range(len(arr)-1) :
        if arr[k] == arr[k+1] :
            cnt += 1
    
    if cnt == len(arr)-1 :
        torf = False

    else :
        if arr[0] != arr[1] :
            for j in range(2, len(arr)) :
                if arr[j] != arr[j-1]:
                     torf = False

        elif arr[-2] != arr[-1] :
            for j in range(1, len(arr)-1) :
                if arr[j] != arr[j-1] :
                    torf = False

        else :
            torf = False

    if torf :
        ans += 1

print(ans)