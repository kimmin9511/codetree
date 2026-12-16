n = int(input())
arr = list(map(int, input().split()))

_list = sorted(arr)

while True :
    if arr == _list :
        break

    for i in range(n-1) :
        if arr[i] > arr[i+1] :
            tmp = arr[i]
            arr[i] = arr[i+1]
            arr[i+1] = tmp

for elem in arr :
    print(elem, end=" ")