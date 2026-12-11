"""챌린지 공통 설정과 경로 규칙. check_files.py, update_progress.py가 함께 쓴다."""
import json
import re
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_cfg = json.loads((ROOT / ".github" / "challenge.json").read_text(encoding="utf-8"))

MEMBERS = _cfg["members"]
PLATFORMS = _cfg["platforms"]
WEEKLY_GOAL = _cfg["weekly_goal"]
COMPILE_SKIP_PLATFORMS = set(_cfg.get("compile_skip_platforms", []))
EXTENSIONS = ("java", "cpp", "py")

KST = timezone(timedelta(hours=9))
START = datetime.fromisoformat(_cfg["start_date"]).replace(tzinfo=KST)

# {이름}/{플랫폼}/{문제번호}_{문제명}.{확장자}
SOLUTION_RE = re.compile(
    r"^(?P<member>{m})/(?P<platform>{p})/(?P<id>[0-9]+)_(?P<title>[^/\s]+)\.(?P<ext>{e})$".format(
        m="|".join(map(re.escape, MEMBERS)),
        p="|".join(map(re.escape, PLATFORMS)),
        e="|".join(EXTENSIONS),
    )
)

INFRA_FILES = {"README.md", ".gitignore", ".gitattributes"}


def normalize(path):
    # macOS에서 만든 한글 파일명(NFD)도 같은 문자열로 취급
    return unicodedata.normalize("NFC", path)


def parse(path):
    m = SOLUTION_RE.match(normalize(path))
    return m.groupdict() if m else None


def is_infra(path):
    path = normalize(path)
    if path in INFRA_FILES or path.startswith(".github/"):
        return True
    return any(path == f"{member}/.gitkeep" for member in MEMBERS)


def week_of(dt):
    """KST 기준 주차(1부터). 시작 전이면 None."""
    delta = dt.astimezone(KST) - START
    if delta.total_seconds() < 0:
        return None
    return delta.days // 7 + 1


def week_range(week):
    start = START + timedelta(weeks=week - 1)
    return start.date(), (start + timedelta(days=6)).date()
