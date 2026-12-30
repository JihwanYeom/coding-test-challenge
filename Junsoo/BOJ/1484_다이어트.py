# https://www.acmicpc.net/problem/1484
import math

G = int(input())
# a = 현재 몸무게
# b = 성원이가 기억하는 몸무게

# a^2 - b^2 = G
# a^2 - b^2 = 15
# 3 5 => a = 4, b = 1
# 1 15 => a = 8, b = 7
# (a - b)(a + b)= G

# 가능한 모든 현재 가능한 몸무게
def solve(G) -> list:
    ans = []

    # 두 자연수의 곱이 G를 만드는 모든 경우 중에서 a + b, a - b 인 조건을 만족하는 수를 찾기
    for i in range(math.floor(math.sqrt(G)), 0, -1):
        l = i
        r = (G // l)

        a = (l + r) // 2
        b = r - a

        if (a + b) * (a - b) == G and b != 0:
            ans.append(a)

    if not ans:
        return [-1]

    return ans

for ans in solve(G):
    print(ans)
