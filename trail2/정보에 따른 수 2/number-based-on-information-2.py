T, a, b = map(int, input().split())
c = []
x = []
for _ in range(T):
    char, pos = input().split()
    c.append(char)
    x.append(int(pos))

arr = [0] * 1001
cnt = 0

for i in range(T) :
    arr[x[i]] = c[i]

for k in range(a, b+1) :
    m1 = 1000
    m2 = 1000
    
    for num in range(len(arr)) :
        if arr[num] == 'S' :
            m1 = min(m1, abs(k - num))

        if arr[num] == 'N' :
            m2 = min(m2, abs(k - num))

    if m1 <= m2 :
        cnt += 1

print(cnt)