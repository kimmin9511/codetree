n, m = map(int, input().split())
arr = list(map(int, input().split()))

cnt = 0

start = 0

while True :
    if start >= n :
        break

    if arr[start] == 1 :
        start += 1+2*m
        cnt += 1

    else :
        start += 1
    
print(cnt)