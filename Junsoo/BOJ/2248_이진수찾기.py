# https://www.acmicpc.net/problem/2248

# N 이진수의 자리수
# L 1의 최대 개수
# I 찾으려는 이진수의 순서
N, L, I = map(int, input().split())

# cnt[n][l] n자리 이진수 중 1이 l개 이하인 이진수의 개수
cnt = [[1] * (L + 1) for _ in range(N + 1)]

for n in range(1, N + 1):
    for l in range(1, L + 1):
        # 맨 앞자리가 0인 경우 + 맨 앞자리가 1인 경우
        cnt[n][l] = cnt[n - 1][l] + cnt[n - 1][l - 1]

# 앞자리부터 0을 놓았을 때의 개수와 I를 비교해서 0인지 1인지 찾기
def solve(N, L, I):
    ans = ""

    for n in range(N - 1, -1, -1):
        # 0을 놓았을 때 만들 수 있는 개수 안에 I번째가 있으면 0
        if I <= cnt[n][L]:
            ans += "0"
        # 없으면 1을 놓고 0으로 시작하는 이진수의 개수만큼 건너뛴다
        else:
            ans += "1"
            I -= cnt[n][L]
            L -= 1

    return ans

print(solve(N, L, I))
