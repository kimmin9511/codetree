n, k = map(int, input().split())
x = []
c = []
for _ in range(n):
    pos, char = input().split()
    x.append(int(pos))
    c.append(char)

r = 10000
arr = [0] * (r+1)

for i in range(n) :
    if c[i] == 'G' :
        arr[x[i]] = 1

    elif c[i] == 'H' :
        arr[x[i]] = 2

max_val = 0

for j in range(r-k+1) :
    sum = 0
    for l in range(j, j+k+1) :
        sum += arr[l]
    max_val = max(max_val, sum)

print(max_val)
        