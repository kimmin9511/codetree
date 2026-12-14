n = int(input())
arr = list(map(int, input().split()))

ans = 0

_list = sorted(arr)

num = 0

if arr != _list :
    
    for i in range(n-1, -1, -1) :
        if arr[i-1] > arr[i] :
            num = i-1
            ans = num + 1
            break

print(ans)