n = int(input())
arr = list(map(int, input().split()))

def merge_sort(arr, low, high) :
    if low < high :
        mid = (low + high) // 2
        merge_sort(arr, low, mid)
        merge_sort(arr, mid+1, high)
        merge(arr, low, mid, high)


merged_arr = [0 for _ in range(n)]
def merge(arr, low, mid, high) :
    i, j = low, mid+1

    k = low

    while i <= mid and j <= high :
        if arr[i] <= arr[j] :
            merged_arr[k] = arr[i]
            k += 1
            i += 1

        else :
            merged_arr[k] = arr[j]
            k += 1
            j += 1

    while i <= mid :
        merged_arr[k] = arr[i]
        k += 1
        i += 1

    while j <= high :
        merged_arr[k] = arr[j]
        k += 1
        j += 1

    for l in range(low, high+1) :
        arr[l] = merged_arr[l]

    return arr


merge_sort(arr, 0, n-1)

for elem in arr :
    print(elem, end=" ")