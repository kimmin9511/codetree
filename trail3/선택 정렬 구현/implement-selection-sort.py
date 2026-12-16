n = int(input())
arr = list(map(int, input().split()))

def choice_sort() :
    for i in range(n-1) :
        min = i

        for j in range(i+1, n) :
            if arr[j] < arr[min] :
                min = j
        
        tmp = arr[i]
        arr[i] = arr[min]
        arr[min] = tmp


choice_sort()

for elem in arr :
    print(elem, end=" ")