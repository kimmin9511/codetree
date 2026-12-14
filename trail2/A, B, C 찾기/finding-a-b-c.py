arr = list(map(int, input().split()))

for i in range(7) :
    for j in range(i+1, 7) :
        for k in range(j+1, 7) :
            solve = []
            num1, num2, num3 = arr[i], arr[j], arr[k]

            solve.append(num1 + num2)
            solve.append(num2 + num3)
            solve.append(num3 + num1)
            solve.append(num1 + num2 + num3)

            cnt = 0
            for l in range(7) :
                if l != i and l != j and l != k :
                    if arr[l] in solve :
                        cnt += 1

            if cnt == 4 :
                _list = []
                _list.append(num1)
                _list.append(num2)
                _list.append(num3)
                _list.sort()
                
                for elem in _list :
                    print(elem, end=" ")

                break