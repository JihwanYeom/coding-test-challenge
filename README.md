# 코딩테스트 챌린지

매주 **5문제**씩 풀고, 풀 때마다 PR로 인증합니다.

## 📊 달성 현황

<!-- PROGRESS:START -->
챌린지는 **12/14(월)**에 시작합니다.
<!-- PROGRESS:END -->

> 이 표는 GitHub Actions가 자동으로 갱신합니다. 직접 수정하지 마세요.

## 규칙

- **주당 5문제.** 1주차는 2026-12-14(월)에 시작합니다.
- **한 주 = 월요일 00:00 ~ 일요일 23:59 (KST)**
- **main에 머지된 시각** 기준으로 주차를 셉니다. PR을 열기만 하고 머지하지 않으면 집계되지 않습니다.
- 같은 문제는 한 번만 셉니다. 다시 풀었다면 기존 파일을 덮어쓰면 됩니다.

## 파일 규칙

```
{이름}/{플랫폼}/{문제번호}_{문제명}.{확장자}
```

```
Jihwan/
  BOJ/
    1753_최단경로.py
    11053_가장긴증가하는부분수열.py
  PGS/
    42576_완주하지못한선수.py
```

| 플랫폼 | 폴더 | 문제번호 |
|---|---|---|
| 백준 | `BOJ` | 문제 번호 |
| 프로그래머스 | `PGS` | URL의 `lessons/` 뒤 숫자 |
| LeetCode | `LTC` | 문제 번호 |
| SW Expert Academy | `SWEA` | 문제 번호 |

- 문제명에 **공백을 넣지 마세요.** 붙여 쓰거나 `-`로 이어 씁니다. 예) `1_two-sum.py`
- 확장자는 `.java`, `.cpp`, `.py`만 허용합니다.
- 규칙에 맞지 않는 경로는 PR 검사에서 실패합니다.

### 언어별 주의

- **Java**: 클래스명이 `Main`(백준)이나 `Solution`(프로그래머스)이어야 하므로, **`public`을 붙이지 말고** `class Main`으로 선언합니다. 그러면 파일명이 달라도 컴파일됩니다. `package` 선언은 넣지 마세요.
- **C++**: 로컬 테스트용 `freopen`은 지우거나 `#ifndef ONLINE_JUDGE`로 감싸주세요.
- **Python**: 특별히 없습니다.

> LeetCode의 Java/C++ 풀이는 `TreeNode` 같은 정의가 빠져 있어 컴파일 검사를 하지 않습니다. 경로 검사만 합니다.

## 올리는 방법

```bash
git switch main && git pull
git switch -c jihwan/boj-1753            # 브랜치: {이름 소문자}/{플랫폼}-{번호}

# 풀이 파일 추가
git add Jihwan/BOJ/1753_최단경로.py
git commit -m "BOJ 1753 최단경로"
git push -u origin jihwan/boj-1753
```

1. GitHub에서 PR을 엽니다. 제목은 `[Jihwan] BOJ 1753 최단경로` 형식입니다.
2. **풀이 검사**가 통과하면 본인이 **Squash and merge** 합니다. 리뷰는 필요 없습니다.

`gh` CLI를 쓴다면 이렇게 해도 됩니다.

```bash
gh pr create --fill
gh pr checks --watch && gh pr merge --squash --delete-branch
```

> 한 브랜치로는 PR을 하나만 열 수 있으니 **문제마다 새 브랜치**를 만드세요.

## 레포 관리자 설정 (최초 1회)

- **Settings → General → Pull Requests**
  - `Allow squash merging`만 켜기
  - `Automatically delete head branches` 켜기
- **Settings → Actions → General → Workflow permissions**
  - `Read and write permissions` 선택 (현황표 자동 커밋용)
- main에 **브랜치 보호 규칙을 걸지 마세요.** Actions 봇이 README를 직접 커밋하는데, 보호 규칙이 있으면 이 커밋이 막힙니다.
- 시작일·주당 문제 수·멤버·플랫폼은 `.github/challenge.json`에서 바꿀 수 있습니다.
