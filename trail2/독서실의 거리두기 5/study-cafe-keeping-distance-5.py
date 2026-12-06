N = int(input())
seat = input()

ans = 0

for i in range(N) :
    arr = []
    for num in seat :
        arr.append(int(num))

    if arr[i] == 0 :
        arr[i] = 1

        distance = []
        for j in range(N) :
            for k in range(j+1, N) :
                if arr[j] == 1 and arr[k] == 1 :
                    distance.append(k-j)

        find_num = min(distance)
        
        ans = max(ans, find_num)

        arr[i] = 0
    
print(ans)