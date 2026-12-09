n, m, p = map(int, input().split())
messages = [tuple(input().split()) for _ in range(m)]
c = [msg[0] for msg in messages]
u = [int(msg[1]) for msg in messages]

arr = []
num = 65

if p == 1 and u[0] == 0 :
    print()

else :
    for i in range(n) :
        arr.append(chr(num+i))

    solve = []
    for j in range(m) :
        if j >= p-1 or u[j] == u[p-1]:
            if c[j] not in solve :
                solve.append(c[j])

    solve.sort()
    for word in arr :
        if word not in solve :
            print(word, end=" ")
        
