# https://www.acmicpc.net/problem/19539

# N 나무의 개수
# M 갊자가 원하는 나무의 높이
N = int(input())
M = list(map(int, input().split()))

# 작은 나무는 1씩 가장 큰 나무는 2씩 빼서 찾기
def solve(N, M):
    # 물을 한 번 줄 때마다 높이의 합이 3씩 늘어난다
    if sum(M) % 3 != 0:
        return "NO"

    M = sorted(M)

    front = 0
    end = N - 1

    while front < end:
        if M[end] == 1 and front < end:
            return "NO"
        elif M[front] * 2 < M[end]:
            M[end] = M[end] - M[front] * 2
            front += 1
            if M[end] == 1:
                M[front] += 1
                end -= 1

        elif M[front] * 2 > M[end]:
            M[front] = M[front] - (M[end] // 2)
            if M[end] % 2 == 1:
                M[front] += 1
            end -= 1

        elif M[front] * 2 == M[end]:
            front += 1
            end -= 1

    if end == front:
        if M[front] % 3 == 0:
            return "YES"
        else:
            return "NO"
    else:
        return "YES"

print(solve(N, M))