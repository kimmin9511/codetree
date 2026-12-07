N, K = map(int, input().split())
num = [int(input()) for _ in range(N)]

max_num = 1000000
arr = [0] * (max_num + 1)

_list = ['X'] * N

ans = 0

for i in range(N) :
    for j in range(i+1, N) :
        if num[i] == num[j] and j - i <= K :
            
            if _list[i] == 'X' and _list[j] == 'X' :
                arr[num[i]] += 2
                _list[i], _list[j] = 'O', 'O'

            elif _list[i] == 'O' and _list[j] == 'X' :
                arr[num[i]] += 1
                _list[j] = 'O'

            elif _list[i] == 'X' and _list[j] == 'O' :
                arr[num[i]] += 1
                _list[i] = 'O'

            else :
                continue

if max(arr) == 0 :
    ans = 0

else :
    solve = []

    for k in num :
        if arr[k] == max(arr) :
            solve.append(k)

    ans = max(ans, solve[-1])

print(ans)