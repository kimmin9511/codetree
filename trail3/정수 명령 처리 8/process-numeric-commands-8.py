N = int(input())
command = []
num = []

for _ in range(N):
    line = input().split()
    command.append(line[0])
    if line[0] in ["push_front", "push_back"]:
        num.append(int(line[1]))
    else:
        num.append(0)

arr = []

for i in range(N) :
    if command[i] == 'push_front' :
        arr = [num[i]] + arr
        
    elif command[i] == 'push_back' :
        arr.append(num[i])

    elif command[i] == 'pop_front' :
        k = arr[0]
        arr.pop(0)
        print(k)

    elif command[i] == 'pop_back' :
        k = arr[-1]
        arr.pop(-1)
        print(k)

    elif command[i] == 'size' :
        print(len(arr))

    elif command[i] == 'empty' :
        if len(arr) == 0 :
            print(1)

        else :
            print(0)

    elif command[i] == 'front' :
        print(arr[0])

    elif command[i] == 'back' :
        print(arr[-1])