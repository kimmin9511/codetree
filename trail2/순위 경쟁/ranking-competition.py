n = int(input())
c, s = [], []
for _ in range(n):
    ci, si = input().split()
    c.append(ci)
    s.append(int(si))

A, B, C = 0, 0, 0

solve = []

for i in range(n) :
    arr = []

    if c[i] == 'A' :
        A += s[i]

    elif c[i] == 'B' :
        B += s[i]

    else :
        C += s[i]

    num = max(A, B, C)

    if A == num :
        arr.append('A')

    if B == num :
        arr.append('B')

    if C == num :
        arr.append('C')

    solve.append(arr)

cnt = 1

torf = 0
for k in range(n) :
    if s[i] == 0 :
        torf += 1

if torf != n :
    for j in range(1, n) :
        if solve[j] != solve[j-1] :
            cnt += 1

else :
    cnt = 0

print(cnt)