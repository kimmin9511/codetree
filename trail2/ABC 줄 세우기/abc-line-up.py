n = int(input())
arr = list(input().split())

cnt = 0
num = 65
_list = []

for i in range(26) :
    _list.append(chr(65+i))

for j in range(n) :
    if arr[j] == _list[j] :
        continue

    else :
        for k in range(arr.index(_list[j]), j, -1) :
            word = arr[k-1]
            arr[k-1] = arr[k]
            arr[k] = word

            cnt += 1

print(cnt)