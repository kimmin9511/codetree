n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]
x1, x2 = zip(*segments)
x1, x2 = list(x1), list(x2)

arr = [0] * 101

for i in range(n) :
    for j in range(x1[i], x2[i] + 1) :
        
        arr[j] += 1

torf = False
for num in arr :
    if num == n :
        torf = True

if torf :
    print("Yes")

else :
    print("No")