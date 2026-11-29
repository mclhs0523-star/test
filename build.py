"""Build the site from src/page.html.

- index.html            : 저장소용. 폰트와 사진을 상대 경로로 불러온다.
- dist/artifact.html    : 미리보기용. 폰트를 data URI로 넣는다(사진은 함께 올린다).

폰트는 페이지에 실제로 쓰인 글자만 남기도록 서브셋한다. 입력칸에 쓰이는
플라이트 산스는 KS X 1001 한글 2,350자를 모두 넣는다.
"""
import base64, json, pathlib, re
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).parent
SRC = (ROOT / "src/page.html").read_text(encoding="utf-8")
TIDE = json.loads((ROOT / "data/tide-jeju-2026-11_2027-01.json").read_text(encoding="utf-8"))
page = SRC.replace("/*TIDE_DATA*/{}", json.dumps(TIDE, ensure_ascii=False, separators=(",", ":")))

ascii_set = "".join(chr(c) for c in range(0x20, 0x7F)) + "–—·…‘’“”−→←"
used = set(page) | set(ascii_set)
ksx = set()
for hi in range(0xB0, 0xC9):
    for lo in range(0xA1, 0xFF):
        try: ksx.add(bytes([hi, lo]).decode("euc-kr"))
        except UnicodeDecodeError: pass

fonts = {
    "EF_jejudoldam.woff2": used,
    "JejuMyeongjo-Regular.woff2": used,
    "FlightSans-Regular.woff2": used | ksx,
    "FlightSans-Bold.woff2": used | ksx,
}
out_dir = ROOT / "fonts/sub"; out_dir.mkdir(parents=True, exist_ok=True)
for name, chars in fonts.items():
    font = TTFont(ROOT / "fonts" / name)
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.name_IDs = ["*"]; opts.notdef_outline = True
    sub = subset.Subsetter(opts); sub.populate(text="".join(sorted(c for c in chars if c.strip() or c == " ")))
    sub.subset(font); font.flavor = "woff2"; font.save(out_dir / name)
    print(f"{name}: {(ROOT/'fonts'/name).stat().st_size//1024}KB -> {(out_dir/name).stat().st_size//1024}KB")

head = '<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
(ROOT / "index.html").write_text(head + page.replace("<style>", "</head>\n<body>\n<style>", 1) + "\n</body>\n</html>\n", encoding="utf-8")

def inline(m):
    data = base64.b64encode((ROOT / m.group(1)).read_bytes()).decode()
    return f'url("data:font/woff2;base64,{data}")'
art = re.sub(r'url\("(fonts/sub/[^"]+)"\)', inline, page)
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist/artifact.html").write_text(art, encoding="utf-8")
print("index.html", (ROOT / "index.html").stat().st_size // 1024, "KB; dist/artifact.html", (ROOT / "dist/artifact.html").stat().st_size // 1024, "KB")
