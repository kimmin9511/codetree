n, k = map(int, input().split())
arr = list(map(int, input().split()))

max_val = 0

for i in range(n-k+1) :
    sum = 0
    for j in range(i, i+k) :
        sum += arr[j]

    if sum >= max_val :
        max_val = sum
        sum = 0 

print(max_val)