import sys

N = int(input())
heights = [int(input()) for _ in range(N)]

INT_MAX = sys.maxsize
cost = INT_MAX

for i in range(84) :
    Low = i
    High = i + 17

    ans = 0
    for num in heights :
        if num < Low :
            ans += (Low - num)**2

        elif num > High :
            ans += (High - num)**2

        else :
            continue

    cost = min(cost, ans)

print(cost)
