n = int(input())
c = []
s = []
for _ in range(n):
    ci, si = input().split()
    c.append(ci)
    s.append(int(si))

A, B = 0, 0

solve = []

for i in range(n) :
    if c[i] == 'A' :
        A += s[i]

    else :
        B += s[i]

    if A > B :
        solve.append(1)

    elif A < B :
        solve.append(2)
    
    else :
        solve.append(0)

cnt = 1
num = 0
for k in range(n) :
    num += solve[k]

if num == 0 :
    cnt = 0

else :
    for j in range(1, n) :
        if solve[j] != solve[j-1] :
            cnt += 1

print(cnt)