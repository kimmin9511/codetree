pos = list(map(int, input().split()))

cnt = 0

while True :
    pos.sort()

    if pos[1] - pos[0] == 1 and pos[2] - pos[1] == 1 :
        break

    elif pos[1] - pos[0] == 2 or pos[2] - pos[1] == 2 :
        cnt += 1
        break

    else :
        cnt += 2
        break
        # num1 = pos[1] - pos[0]
        # num2 = pos[2] - pos[1]

        # if num1 > num2 :
        #     if num2 == 1 :
        #         cnt += 2
        #         break

        #     elif num2 == 2 :
        #         cnt += 2
        #         break

            
            
        # elif num1 < num2 :

        # else :
        #     cnt += 2
        #     break
        

print(cnt)