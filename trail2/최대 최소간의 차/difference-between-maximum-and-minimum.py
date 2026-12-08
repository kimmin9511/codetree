import sys

n, k = map(int, input().split())
arr = list(map(int, input().split()))

INT_MAX = sys.maxsize
ans = INT_MAX

for i in range(1, 10001) :
    Low = i
    High = i + k

    cost = 0
    for num in arr :
        if num < Low :
            cost += Low - num

        elif num > High :
            cost += num - High

        else :
            continue

    ans = min(ans, cost)

print(ans)