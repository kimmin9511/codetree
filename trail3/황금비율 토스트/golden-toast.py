n, m = map(int, input().split())
s = input()

commands = []
for _ in range(m):
    cmd = input().split()
    if len(cmd) == 1:
        commands.append((cmd[0],))
    else:
        commands.append((cmd[0], cmd[1]))

arr = []
it = n

for word in s :
    arr.append(word)

for i in range(m) :
    if commands[i][0] == 'L' :
        if it == 0 :
            continue

        it -= 1

    elif commands[i][0] == 'R' :
        if it == n :
            continue

        it += 1

    elif commands[i][0] == 'D' :
        if it == n :
            continue

        arr.pop(it)
        n -= 1

    elif commands[i][0] == 'P' :
        if it == n :
            arr.append(commands[i][1])
            it += 1
            n += 1

        else :
            arr.insert(it, commands[i][1])

            if it != n :
                it += 1
            n += 1

    # print(arr, it, n)

for elem in arr :
    print(elem, end="")