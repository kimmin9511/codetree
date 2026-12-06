N, K = map(int, input().split())
arr = [int(input()) for _ in range(N)]

ans = 0

for i in range(N) :
    num = 0
    _list = []
    _list.append(arr[i])

    for j in range(N) :
        if j != i :
            if 0 <= arr[j] - _list[0] <= K :
                _list.append(arr[j])
                
    num = len(_list)

    ans = max(ans, num)

print(ans)

    

