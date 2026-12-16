n = int(input())
arr = list(map(int, input().split()))

k = 0
max_num = str(max(arr))

for _ in max_num :
    k += 1

def flag_sort() :
    global k
    global arr

    for pos in range(k) :
        new_arr = [
            [] for _ in range(10)
        ]

        for i in range(n) :
            digit = int((arr[i]//pow(10, pos))%10)
            new_arr[digit].append(arr[i])

        store_arr = []

        for j in range(10) :
            for l in range(len(new_arr[j])) :
                store_arr.append(new_arr[j][l])

        arr = store_arr


flag_sort()

for elem in arr :
    print(elem, end=" ")