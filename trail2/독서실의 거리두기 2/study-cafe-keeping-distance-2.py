import sys

N = int(input())
seats = list(input())

INT_MIN = -sys.maxsize
ans = INT_MIN

for i in range(N) :
    if seats[i] == '1' :
        continue

    else :
        solve = []
        arr = []
        seats[i] = '1'

        for j in range(N) :
            if seats[j] == '1' :
                arr.append(j)

        for k in range(1, len(arr)) :
            solve.append(arr[k] - arr[k-1])

        ans = max(ans, min(solve))

        seats[i] = '0'


print(ans)