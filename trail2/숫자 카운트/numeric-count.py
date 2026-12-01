n = int(input())
a, b, c = [], [], []
for _ in range(n):
    num, cnt1, cnt2 = map(int, input().split())
    a.append(str(num))
    b.append(cnt1)
    c.append(cnt2)

arr = []

for i in range(1,10) :
    for j in range(1,10) :
        for k in range(1,10) :
            if i != j and j != k and k != i :
                arr.append(i*100 + j*10 + k)

cnt = 0

for num in arr :
    num = str(num)
    cnt3 = 0

    for i in range(n) :
        cnt1, cnt2 = 0, 0
        for j in range(3) :
            if num[j] == a[i][j] :
                cnt1 += 1

            elif num[j] in a[i] :
                cnt2 += 1

        if cnt1 == b[i] and cnt2 == c[i] :
            cnt3 += 1

    if cnt3 == n :
        cnt += 1

print(cnt)

    


        








