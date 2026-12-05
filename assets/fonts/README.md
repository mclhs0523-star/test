# 폰트

모두 [눈누](https://noonnu.cc)에서 찾은 상업용 무료 폰트. 원본을 KS X 1001 한글 2350자 + ASCII + 자주 쓰는 기호 + `index.html`에 쓰인 모든 글자로 서브셋해 woff2로 변환함(원본 OTF 3.8MB → 약 130KB).
목록에 없는 글자는 CSS 대체 폰트(시스템 고딕)로 표시됨.

| 파일 | CSS 이름 / 변수 | 쓰임 | 원본 | 라이선스 |
|---|---|---|---|---|
| DNFForgedBlade-Bold.woff2 | `NdDisplay` / `--fd` | 제목, 숫자 타일, 카드 이름, 피해 숫자 | [던파 연단된 칼날](https://noonnu.cc/font_page/1231) Bold · ㈜네오플 | 무료·상업 사용·수정·임베딩 허용, 폰트 자체 판매 금지, 저작권 안내 유지 |
| DNFForgedBlade-Medium.woff2 | `NdUI` / `--fu` | 버튼, HUD, 라벨 등 UI 기본 | 던파 연단된 칼날 Medium · ㈜네오플 | 위와 같음 |
| MaruBuri-SemiBold.woff2 | `NdText` (400~600) / `--ft` | 규칙·툴팁·설명 문장 | [마루 부리](https://noonnu.cc/font_page/487) · 네이버/네이버문화재단 | 나눔글꼴 라이선스(OFL 계열): 무료·수정·재배포 허용, 폰트 자체 판매 금지 |
| MaruBuri-Bold.woff2 | `NdText` (700~900) / `--ft` | 카드 효과 설명 | 마루 부리 Bold | 위와 같음 |

서브셋 다시 만들기 (글자를 추가했는데 네모로 나올 때):
```
pip install fonttools brotli
pyftsubset 원본.otf --text-file=chars.txt --flavor=woff2 --layout-features='*' --output-file=assets/fonts/이름.woff2
```
원본 받는 곳: 던파 `https://cdn.df.nexon.com/img/common/font/DNFForgedBlade-{Bold,Medium}.otf`, 마루 부리 `https://hangeul.pstatic.net/hangeul_static/webfont/MaruBuri/MaruBuri-{SemiBold,Bold}.woff2`

검토했으나 안 쓴 후보: 넥슨 워헤이븐(수정 금지 라이선스라 서브셋 불가, 숫자가 좁음), 단조(`·` `→` 글리프 없음), 함렛, 카페24 클래식타입, 스텔라체.
