N = int(input())
seat = input()

ans = 0

for i in range(N) :
    arr = []

    for num in seat :
        arr.append(int(num))

    if arr[i] == 0 :
        arr[i] = 1

        for j in range(i+1, N) :

            if arr[j] == 0 :
                arr[j] = 1

                distance = []
                for k in range(N) :
                    for l in range(k+1, N) :
                        if arr[k] == 1 and arr[l] == 1 :
                            distance.append(l-k)
                            
                find_num = min(distance)

                ans = max(ans, find_num)

                arr[j] = 0

        arr[i] = 0

print(ans)