import sys
N, H, T = map(int, input().split())
arr = list(map(int, input().split()))

INT_MAX = sys.maxsize
min_val = INT_MAX

for i in range(N-T+1) :
    sum = 0
    for j in range(i, i+T) :
        sum += abs(arr[j]-H)
    min_val = min(min_val, sum)

print(min_val)

