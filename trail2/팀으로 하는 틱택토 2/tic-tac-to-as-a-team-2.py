inp = [input() for _ in range(3)]

cnt = 0
solve = []

for i in range(3) :

    arr = []
    for j in range(3) :
        arr.append(inp[i][j])

    arr.sort()
    if (arr[1], arr[2]) not in solve and (arr[0] == arr[1] and arr[1] != arr[2]) :
        solve.append((arr[1], arr[2]))
        cnt += 1

    elif (arr[0], arr[1]) not in solve and (arr[0] != arr[1] and arr[1] == arr[2]) :
        solve.append((arr[0], arr[1]))
        cnt += 1

    arr = []
    for k in range(3) :
        arr.append(inp[k][i])

    arr.sort()
    if (arr[1], arr[2]) not in solve and (arr[0] == arr[1] and arr[1] != arr[2]) :
        solve.append((arr[1], arr[2]))
        cnt += 1

    elif (arr[0], arr[1]) not in solve and (arr[0] != arr[1] and arr[1] == arr[2]) :
        solve.append((arr[0], arr[1]))
        cnt += 1

    arr = []
    for l in range(3) :
        arr.append(inp[l][l])

    arr.sort()
    if (arr[1], arr[2]) not in solve and (arr[0] == arr[1] and arr[1] != arr[2]) :
        solve.append((arr[1], arr[2]))
        cnt += 1

    elif (arr[0], arr[1]) not in solve and (arr[0] != arr[1] and arr[1] == arr[2]) :
        solve.append((arr[0], arr[1]))
        cnt += 1

    arr = []
    for l in range(3) :
        arr.append(inp[l][2-l])

    arr.sort()
    if (arr[1], arr[2]) not in solve and (arr[0] == arr[1] and arr[1] != arr[2]) :
        solve.append((arr[1], arr[2]))
        cnt += 1

    elif (arr[0], arr[1]) not in solve and (arr[0] != arr[1] and arr[1] == arr[2]) :
        solve.append((arr[0], arr[1]))
        cnt += 1

print(cnt)