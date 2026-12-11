"""PR에서 추가·수정된 파일의 경로 규칙과 컴파일 여부를 검사한다.

사용법: python check_files.py <base_sha> <head_sha>
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from challenge import COMPILE_SKIP_PLATFORMS, ROOT, is_infra, normalize, parse

PATH_RULE = "{이름}/{플랫폼}/{문제번호}_{문제명}.{java|cpp|py}  예) Jihwan/BOJ/1753_최단경로.py"

errors = []


def _escape(value, prop=False):
    value = value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return value.replace(":", "%3A").replace(",", "%2C") if prop else value


def error(path, msg):
    errors.append((path, msg))
    # GitHub Actions 어노테이션: PR의 Files changed 탭에 표시된다
    print(f"::error file={_escape(path, prop=True)}::{_escape(msg)}")


def changed_files(base, head):
    out = subprocess.run(
        ["git", "diff", "-z", "--name-only", "--diff-filter=ACMR", f"{base}...{head}"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    return [normalize(p) for p in out.split("\0") if p]


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0, (result.stdout + result.stderr).strip()


def check_java(path, src):
    if re.search(r"^\s*package\s", src, re.M):
        error(path, "package 선언을 지워주세요 (백준·프로그래머스에서 컴파일 에러가 납니다)")
    with tempfile.TemporaryDirectory() as out:
        ok, log = run(["javac", "-encoding", "UTF-8", "-d", out, str(ROOT / path)])
    if not ok:
        error(path, "Java 컴파일 실패\n" + log)


def check_cpp(path, src):
    if "freopen" in src and "ONLINE_JUDGE" not in src:
        error(path, "freopen이 남아 있습니다. 지우거나 #ifndef ONLINE_JUDGE로 감싸주세요")
    ok, log = run(["g++", "-std=gnu++17", "-fsyntax-only", str(ROOT / path)])
    if not ok:
        error(path, "C++ 컴파일 실패\n" + log)


def check_py(path, src):
    try:
        compile(src, path, "exec")
    except SyntaxError as e:
        error(path, f"Python 문법 오류 ({e.lineno}행): {e.msg}")


CHECKERS = {"java": check_java, "cpp": check_cpp, "py": check_py}


def main():
    if len(sys.argv) != 3:
        sys.exit("사용법: python check_files.py <base_sha> <head_sha>")

    files = changed_files(sys.argv[1], sys.argv[2])
    solutions = 0
    for path in files:
        if is_infra(path):
            continue
        info = parse(path)
        if info is None:
            error(path, "파일 경로가 규칙과 다릅니다. " + PATH_RULE)
            continue
        solutions += 1
        src = (ROOT / path).read_text(encoding="utf-8")
        ext = info["ext"]
        if info["platform"] in COMPILE_SKIP_PLATFORMS and ext != "py":
            print(f"건너뜀 (컴파일 검사 제외 플랫폼): {path}")
            continue
        CHECKERS[ext](path, src)
        print(f"검사 완료: {path}")

    print(f"\n풀이 파일 {solutions}개 검사, 문제 {len(errors)}건")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
