# https://www.acmicpc.net/problem/14466
from math import factorial

# N X N 격자
# K 마리 소
# R개의 목초지 길의 개수

N, K, R = map(int, input().split())

r_pos = []
for r in range(R):
    # 길의 정보
    x1, y1, x2, y2 = map(int, input().split())
    r_pos.append((x1, y1, x2, y2))

k_pos = []

# 소의 위치
for k in range(K):
    kx, ky = map(int, input().split())
    k_pos.append([kx, ky])

# 소를 기준으로 길을 건너지 않고 갈수 있는 목초지 덩어리를 확인한다 BFS
pasture = [[0] * (N + 1) for _ in range(N + 1)]

from collections import deque
area = 0
dx = [0, 0, 1, -1]
dy = [1, -1, 0, 0]

def BFS(cowx, cowy, area_num):
    q = deque()
    q.append((cowx, cowy))
    pasture[cowx][cowy] = area_num

    while q:
        x, y = q.popleft()

        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            if 0 < nx < N + 1 and 0 < ny < N + 1 and pasture[nx][ny] == 0 and (x, y, nx, ny) not in r_pos and (nx, ny, x, y) not in r_pos:
                pasture[nx][ny] = area_num
                q.append((nx, ny))

# 같은 덩어리에 있는 소끼리는 덩어리를 확인하지 않는다
cow_cnt = [0]
for cow in k_pos:
    cowx, cowy = cow[0], cow[1]

    if pasture[cowx][cowy] == 0:
        area += 1
        cow_cnt.append(1)
        BFS(cowx, cowy, area)
    else:
        cow_cnt[pasture[cowx][cowy]] += 1

# 각 덩어리에 있는 소개수 끼리의 경우의 수를 구한다
ans = 0

for i in range(1, len(cow_cnt)):
    for j in range(i + 1, len(cow_cnt)):
        ans += cow_cnt[i] * cow_cnt[j]

print(ans)
