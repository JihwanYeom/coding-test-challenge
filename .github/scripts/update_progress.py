"""main 히스토리를 읽어 README의 주차별 달성 현황표를 갱신한다.

- 풀이 파일이 main에 처음 추가된 시각(머지 시각, KST)으로 주차를 정한다.
- 같은 사람·같은 플랫폼·같은 문제번호는 한 번만 센다 (수정·이름 변경은 다시 세지 않음).
- 지금 저장소에 없는(삭제된) 풀이는 세지 않는다.

사용법: python update_progress.py [--now 2026-12-20T12:00:00+09:00]
"""
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

from challenge import KST, MEMBERS, ROOT, START, WEEKLY_GOAL, normalize, parse, week_of, week_range

README = ROOT / "README.md"
MARK_START = "<!-- PROGRESS:START -->"
MARK_END = "<!-- PROGRESS:END -->"
WEEKDAYS = "월화수목금토일"


def git(*args):
    return subprocess.run(
        ["git", "-c", "core.quotepath=false", *args],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout


def problem_key(info):
    return info["member"], info["platform"], info["id"]


def solved_problems():
    """{(이름, 플랫폼, 번호): 처음 main에 들어온 시각}"""
    present = {problem_key(i) for i in map(parse, git("ls-files").splitlines()) if i}

    first_added = {}
    log = git("log", "--first-parent", "-m", "--diff-filter=A", "--name-only", "--format=@@%cI", "HEAD")
    when = None
    for line in log.splitlines():
        if line.startswith("@@"):
            when = datetime.fromisoformat(line[2:])
            continue
        info = parse(normalize(line.strip())) if line.strip() else None
        if info is None:
            continue
        key = problem_key(info)
        # git log는 최신순이라 계속 덮어쓰면 가장 오래된 추가 시각이 남는다
        if key in present:
            first_added[key] = when
    return first_added


def cell(count, finished):
    if count >= WEEKLY_GOAL:
        return f"✅ {count}/{WEEKLY_GOAL}"
    return f"{'❌' if finished else '🏃'} {count}/{WEEKLY_GOAL}"


def fmt_date(d):
    return f"{d.month}/{d.day}({WEEKDAYS[d.weekday()]})"


def render(now):
    current = week_of(now)
    if current is None:
        return f"챌린지는 **{fmt_date(START.date())}**에 시작합니다."

    counts = defaultdict(lambda: defaultdict(int))
    totals = defaultdict(int)
    for (member, _, _), when in solved_problems().items():
        week = week_of(when)
        if week is None:
            continue  # 시작 전에 올린 풀이는 집계하지 않음
        counts[week][member] += 1
        totals[member] += 1

    lines = [
        "| 주차 | 기간 | " + " | ".join(MEMBERS) + " |",
        "|---|---|" + "---|" * len(MEMBERS),
    ]
    for week in range(current, 0, -1):
        start, end = week_range(week)
        label = f"**{week}주차**" if week == current else f"{week}주차"
        cells = [cell(counts[week][m], week < current) for m in MEMBERS]
        lines.append(f"| {label} | {fmt_date(start)} ~ {fmt_date(end)} | " + " | ".join(cells) + " |")
    lines.append("| **누적** | | " + " | ".join(f"**{totals[m]}문제**" for m in MEMBERS) + " |")
    lines.append("")
    lines.append(f"_마지막 갱신: {now.astimezone(KST):%Y-%m-%d %H:%M} KST · 🏃 진행 중 · ✅ 달성 · ❌ 미달성_")
    return "\n".join(lines)


def main():
    now = datetime.now(KST)
    if "--now" in sys.argv:
        now = datetime.fromisoformat(sys.argv[sys.argv.index("--now") + 1])

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), re.S)
    if not pattern.search(text):
        sys.exit(f"README.md에 {MARK_START} / {MARK_END} 표시가 없습니다")

    table = render(now)
    README.write_text(pattern.sub(lambda _: f"{MARK_START}\n{table}\n{MARK_END}", text), encoding="utf-8")
    print(table)


if __name__ == "__main__":
    main()
