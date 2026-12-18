n = int(input())
arr = [0] + list(map(int, input().split()))

def hip_sort(arr, n) :
    for i in range(n//2, 0, -1) :
        heapify(arr, n, i)

    for j in range(n, 1, -1) :
        tmp = arr[1]
        arr[1] = arr[j]
        arr[j] = tmp

        heapify(arr, j-1, 1)


def heapify(arr, n, i) :
    largest = i
    num_l, num_r = i*2, i*2+1

    if num_l <= n and arr[num_l] > arr[largest] :
        largest = num_l

    if num_r <= n and arr[num_r] > arr[largest] :
        largest = num_r

    if largest != i :
        tmp = arr[i]
        arr[i] = arr[largest]
        arr[largest] = tmp

        heapify(arr, n, largest)


hip_sort(arr, n)

arr = arr[1:]

for elem in arr :
    print(elem, end=" ")