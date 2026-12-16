N = int(input())
ans = 0
log = []



# start에 있는 c 높이의 탑을 end로 이동시키는 함
def hanoi(start, end, mid, c):
    global ans
    if c == 1:
        ans += 1
        log.append([start, end])
    else:
        hanoi(start, mid, end, c-1)
        ans += 1
        log.append([start, end])
        hanoi(mid, end, start, c-1)

if N <= 20:
    hanoi(1, 3, 2, N)
    print(ans)
    for l in log:
        print(l[0], l[1])

else:
    cnt = [0] * (N + 1)
    cnt[1] = 1
    for i in range(2, N + 1):
        cnt[i] = (cnt[i - 1] * 2) + 1
    print(cnt[N])
