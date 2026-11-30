n = int(input())
arr = list(map(int, input().split()))

cnt1 = 0

for l in range(n) :
    for r in range(l, n) :
        sum = 0
        cnt2 = 0
        for k in range(l, r+1) :
            sum += arr[k]
            cnt2 += 1
        
        sum = sum / cnt2

        if sum in arr[l:r+1] :
            cnt1 += 1

print(cnt1)
