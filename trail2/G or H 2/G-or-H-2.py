n = int(input())
people = [tuple(input().split()) for _ in range(n)]
pos = [int(p[0]) for p in people]
alpha = [p[1] for p in people]

r = max(pos)
arr = [0] * (r+1)

max_val = 0

for num in range(n) :
    arr[pos[num]] = alpha[num]

for i in range(r+1) :
    for j in range(i+1, r+1) :
        cnt1 = 0
        cnt2 = 0
        for k in range(i, j+1) :
            if arr[k] == 'G' :
                cnt1 += 1

            elif arr[k] == 'H' :
                cnt2 += 1
            
        if (arr[i] == 'G' or arr[i] == 'H') and (arr[j] == 'G' or arr[j] == 'H') :
            if (cnt1 == 1 and cnt2 == 0) or (cnt1 == 0 and cnt2 == 1) :
                max_val = 0

            elif cnt1 >= 1 and cnt2 == 0 :
                max_val = max(max_val, j-i)

            elif cnt1 == 0 and cnt2 >= 1 :
                max_val = max(max_val, j-i)

            elif cnt1 == cnt2 :
                max_val = max(max_val, j-i)
    

print(max_val)