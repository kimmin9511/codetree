import sys

n = int(input())
arr = list(map(int, input().split()))

INT_MAX = sys.maxsize
max_diff = INT_MAX

for i in range(n) :
    arr[i] *= 2

    for j in range(n) :
        copy_arr = []
        sum_diff = 0

        for k in range(n) :
            if k == j :
                continue

            copy_arr.append(arr[k])

        for l in range(n-2) :
            sum_diff += abs(copy_arr[l] - copy_arr[l+1])

        max_diff = min(max_diff, sum_diff)
        
    arr[i] //= 2

print(max_diff)