# https://www.acmicpc.net/problem/1394

# chars 암호에 사용할 수 있는 문자들
# password 암호
chars = input()
password = input()
MOD = 900528

# 문자가 N개일 때 암호를 N진법 숫자로 보고 몇 번째인지 찾기
def solve(chars, password):
    N = len(chars)

    # 각 문자가 몇 번째 문자인지 저장한다 (1부터 시작)
    order = {}
    for i in range(N):
        order[chars[i]] = i + 1

    # 한 글자 늘어날 때마다 앞에서 구한 순서에 N을 곱하고 현재 문자의 순서를 더한다
    ans = 0
    for p in password:
        ans = (ans * N + order[p]) % MOD

    return ans

print(solve(chars, password))
