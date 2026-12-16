n = int(input())
arr = list(map(int, input().split()))

def bubble_sort() :
    sorted = False

    while not sorted :
        sorted = True

        for i in range(n-1) :
            if arr[i] > arr[i+1] :
                tmp = arr[i]
                arr[i] = arr[i+1]
                arr[i+1] = tmp

                sorted = False


bubble_sort()

for elem in arr :
    print(elem, end=" ")