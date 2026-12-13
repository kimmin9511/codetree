import sys

n = int(input())
arr = list(map(int, input().split()))

arr.sort()

INT_MAX = sys.maxsize
ans = INT_MAX

_list1 = []
_list2 = []

for i in range(n) :
    _list1.append(arr[i])

for j in range(n, 2*n) :
    _list2.append(arr[j])

for k in range(n) :
    ans = min(ans, _list2[k] - _list1[k])

print(ans)