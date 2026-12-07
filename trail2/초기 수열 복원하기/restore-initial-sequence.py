n = int(input())
adjacent = list(map(int, input().split())) if n >= 2 else []

for i in range(1, n+1) :
    arr = []
    arr.append(i)

    torf = True

    for num in adjacent :
        if num-arr[-1] in arr :
            torf = False

        arr.append(num-arr[-1])

    for j in range(n) :
        if arr[j] <= 0 :
            torf = False
        
    if torf :
        for k in arr :
            print(k, end=" ")

        break

