n = int(input())
h = [int(input()) for _ in range(n)]

ans = 0

for length in range(max(h)+1) :
    arr = []

    for j in range(n) :
        if h[j] <= length :
            arr.append('X') 
        
        else :
            arr.append('O')

    cnt = 0

    for ox in range(len(arr)-1) :
        if arr[0] == 'O' :
            cnt += 1

        if arr[ox] == 'X' and arr[ox+1] == 'O' :
            cnt += 1

        arr[0] = 'X'

    if len(arr) == 1 and arr[0] == 'O' :
        cnt = 1

    ans = max(ans, cnt)

print(ans)
