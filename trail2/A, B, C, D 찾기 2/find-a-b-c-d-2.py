nums = list(map(int, input().split()))

cnt = len(nums)

nums.sort()

solve = []

for i in range(cnt) :
    for j in range(i+1, cnt) :
        for k in range(j+1, cnt) :
            for l in range(k+1, cnt) :
                arr = []
                arr.append(nums[i])
                arr.append(nums[j])
                arr.append(nums[k])
                arr.append(nums[l])

                torf = True

                _list = []
                for x in range(4) :
                    for y in range(4) :
                        if x < y :
                            _list.append(arr[x] + arr[y])

                for num in _list :
                    if num not in nums :
                        torf = False

                _list = []
                for x in range(4) :
                    for y in range(4) :
                        for z in range(4) :
                            if x < y and y < z :
                                _list.append(arr[x] + arr[y] + arr[z])
                    

                for num in _list :
                    if num not in nums :
                        torf = False

                if sum(arr) not in nums :
                    torf = False

                if torf :
                    if arr != solve :
                        for elem in arr :
                            solve.append(elem)

                        for ans in solve :
                            print(ans, end=" ")
                

