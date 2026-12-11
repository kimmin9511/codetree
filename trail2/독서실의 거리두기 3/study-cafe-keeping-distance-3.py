import sys

N = int(input())
seats = list(input())

INT_MAX = -sys.maxsize
ans = INT_MAX

for i in range(N) :
    if seats[i] == '1' :
        continue

    else :
        solve = []
        arr = []
        seats[i] = '1'

        for j in range(N) :
            if seats[j] == '1' :
                solve.append(j)

        for k in range(1, len(solve)) :
            arr.append(solve[k] - solve[k-1])

        num = min(arr)

        ans = max(ans, num)

        seats[i] = '0'

print(ans)