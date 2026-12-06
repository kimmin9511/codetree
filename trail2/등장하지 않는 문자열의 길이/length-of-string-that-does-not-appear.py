N = int(input())
str = input()

ans = 0

for L in range(1, N+1) :
    arr = []
    cnt = 0
    torf = True

    for i in range(N-L+1) :
        arr.append(str[i:i+L])

    for j in range(N-L+1) :
        for k in range(j+1, N-L+1) :
            if arr[j] == arr[k] :
                torf = False

    if torf :
        ans = L
        break


print(ans)
        
                

            
