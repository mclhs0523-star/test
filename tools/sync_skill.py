# SKILL.md의 '내장 파일' 블록을 scripts/의 현재 파일로 다시 채운다.
# 사용법: 패키지 폴더(setup.sh가 있는 곳)에서  python3 -I tools/sync_skill.py   (--check: 다르면 1로 끝냄)
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, "HakSeupJi")
FILES = [("sheet.py", "조판(makeone·bind, PDF·HWPX)"),
         ("final.py", "파이널 정리 조판(지문 원문·구조도·OX, 단독과 모음, PDF)"),
         ("fonts.py", "나눔명조·돋움 준비")]
MARK = "\n## 내장 파일\n"

def build():
    s = open(os.path.join(SK, "SKILL.md"), encoding="utf-8").read()
    head = s[:s.index(MARK)]
    intro = ("\n## 내장 파일\n\nSKILL.md만 설치되어 `scripts/` 폴더가 없을 때 '공통 준비' 단계가 아래 블록을 파일로 꺼낸다. "
             "이 블록은 `scripts/`의 사본이다. 직접 고치지 말고 `scripts/`를 고친 뒤 패키지 폴더에서 "
             "`python3 -I tools/sync_skill.py`를 돌려 다시 넣는다.\n")
    parts = [head, intro]
    for name, what in FILES:
        body = open(os.path.join(SK, "scripts", name), encoding="utf-8").read().rstrip("\n")
        assert "\n```" not in body, f"{name}에 코드 울타리(```)가 있으면 꺼낼 수 없음"
        parts.append(f"\n### {name} — {what}\n<!-- file: {name} -->\n```python\n{body}\n```\n")
    return s, "".join(parts)

if __name__ == "__main__":
    old, new = build()
    if "--check" in sys.argv:
        print("같음" if old == new else "다름: python3 -I tools/sync_skill.py 로 다시 넣을 것"); sys.exit(old != new)
    open(os.path.join(SK, "SKILL.md"), "w", encoding="utf-8").write(new)
    print("SKILL.md 내장 파일 갱신:", ", ".join(n for n, _ in FILES))
