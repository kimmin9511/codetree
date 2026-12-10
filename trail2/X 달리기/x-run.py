X = int(input())

time = 0
speed = 1

while True :
    if X == 0 :
        break

    X -= speed
    time += 1

    ans1, cnt1 = 0, 0

    for i in range(speed+1, 0, -1) :
        ans1 += i
        cnt1 += 1

    if ans1 < X :
        speed += 1

    elif ans1 == X :
        X -= ans1
        time += cnt1

    else :
        ans2, cnt2 = 0, 0

        for j in range(speed, 0, -1) :
            ans2 += j
            cnt2 += 1

        if ans2 < X :
            speed = speed

        elif ans2 == X :
            X -= ans2
            time += cnt2

        else :
            speed -= 1

print(time)