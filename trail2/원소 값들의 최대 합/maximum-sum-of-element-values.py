n, m = map(int, input().split())
arr = [0] + list(map(int, input().split()))

ans = 0

for i in range(1, n+1) :
    sum_list = []
    sum_list.append(arr[i])

    for k in range(m-1) :
        num = sum_list[k]
        sum_list.append(arr[num])

    ans = max(ans, sum(sum_list))

print(ans)