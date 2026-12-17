n = int(input())
arr = list(map(int, input().split()))

def partition(arr, low, high) :
    pivot = high
    i = low - 1

    for j in range(low, high) :
        if arr[j] < arr[pivot] :
            i += 1
            tmp2 = arr[i]
            arr[i] = arr[j]
            arr[j] = tmp2

    i += 1

    tmp3 = arr[i]
    arr[i] = arr[pivot]
    arr[pivot] = tmp3

    return i


def quick_sort(arr, low, high) :
    if low < high :
        pos = partition(arr, low, high)

        quick_sort(arr,low, pos-1)
        quick_sort(arr, pos+1, high)


quick_sort(arr, 0, n-1)

for elem in arr :
    print(elem, end=" ")