import sys

n, m = map(int, input().split())
a = list(map(int, input().split()))

INT_MAX = sys.maxsize
ans = INT_MAX

start = max(a)
final = sum(a)

for num in range(final, start-1, -1) :
    arr = []

    _list = []
    for i in range(n) :
        _list.append(a[i])

        if sum(_list) > num :
            arr.append(_list[:-1])
            _list = [_list[-1]]

    arr.append(_list)

    if len(arr) <= m :
        ans = min(ans, num)

print(ans)
