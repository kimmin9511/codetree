n, k = map(int, input().split())
arr = list(map(int, input().split()))

ans = 101

for num in range(max(arr), 0, -1) :

    _list = []
    for i in range(n) :
        if arr[i] > num :
            _list.append('X')

        else :
            _list.append('O')

    torf = True
    for j in range(n) :
        if _list[0] == 'X' or _list[-1] == 'X' :
            torf = False
            break

        if _list[j] == 'X' :
            if 'O' not in _list[j:j+k] :
                torf = False

    if torf :
        max_num = num

    ans = min(ans, max_num)

print(ans)