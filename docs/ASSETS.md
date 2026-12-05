# 아트 에셋

UI(숫자 타일, 카드 틀, 공격·방어 배지, 버튼, 피해 숫자)는 코드로 그리므로 생성하지 않음.

## 공통 스타일
2D 게임 아트, 슬레이 더 스파이어 같은 손그림 다크 판타지, 굵은 외곽선, 선명한 셀 셰이딩, 왼쪽 위 조명, 보라빛 어두운 색감.

## 현황

| 폴더 | 내용 | 출처 |
|---|---|---|
| `assets/chars/*.webp` | 기사(hero), 경비병, 도적, 점술사, 골렘, 철갑 기사, 암호 군주 | GPT 시트 1 (`tools/cut_sheet.py`) |
| `assets/chars/*.svg` | 도박사, 위조범, 역병 의사, 해골 병사(skel), 가고일(garg) | **직접 그린 임시 그림** |
| `assets/cards/` | sword hammer shield counter swap eye fang wall dice boot armor chest | GPT 시트 3 (`tools/cut_icons.py`) |
| `index.html`의 `ART` | dagger scalpel cards mask chip scroll quill mirror flask smoke drop skull beak cross banner claw | **직접 그린 임시 SVG** |
| `assets/relics/` | lens abacus coin thorns chalice seven | GPT 시트 4 |
| `index.html`의 `ART` | crest whet glass herb (유물) | **직접 그린 임시 SVG** |
| `assets/nodes/` | F E R T B (전투·엘리트·휴식·보물·보스) | GPT 시트 4 아랫줄 |
| `assets/bg/` | hall(전투, 챕터마다 색조 필터) castle(타이틀) parchment(지도) campfire(휴식) | GPT 시트 2 |

원본 시트는 `assets/sheets/`. 시트 1은 배경이 가짜 반투명 흰색이라 흰색 플러드필로 제거했고, 시트 3·4는 진짜 투명 PNG라 격자로 자르기만 함.

### 교체하는 법
- 캐릭터: `assets/chars/키.webp`(투명, 발끝이 이미지 하단, 플레이어는 오른쪽·적은 왼쪽을 봄)를 넣고 `index.html`의 `CH`에서 해당 항목의 `'svg'`를 지우고 원본 가로·세로 픽셀로 고침.
- 카드 아이콘: `assets/cards/키.webp`(정사각, 투명)를 넣고 `ARTIMG`에 키 추가. 유물은 `assets/relics/키.webp` + `RL[키].img=1`.
- 투명 시트를 받으면 `tools/cut_icons.py`의 `grid()` 호출에 파일명·키 목록만 추가해서 자르면 됨.

## GPT 프롬프트: 남은 임시 그림 교체용 (시트 2장)

```
게임 에셋 시트 2장을 순서대로 하나씩 생성해줘. 기존 에셋과 같은 화풍으로 통일해.

[공통 스타일]
2D 게임 아트, 슬레이 더 스파이어 같은 손그림 다크 판타지, 굵은 외곽선, 선명한 셀 셰이딩, 왼쪽 위 조명, 보라빛 어두운 색감. 투명 배경. 각 에셋은 격자 칸 안에 하나씩, 칸 사이에 넉넉한 여백, 서로 겹치지 않게. 글자·라벨·워터마크는 넣지 마.

[시트 A - 캐릭터] 가로 3칸 × 2줄, 모두 전신 옆모습, 발 위치를 같은 높이로 맞춤
1. 도박사: 붉은 롱코트에 금테, 챙 넓은 검은 모자에 트럼프 카드를 꽂음, 한 손에 부채꼴로 편 카드, 능글맞은 표정 (오른쪽을 봄)
2. 위조범: 청록 후드 망토, 그늘진 얼굴에 금테 외눈 안경, 가죽 조끼와 서류 가방, 거대한 깃펜을 세검처럼 듦 (오른쪽)
3. 역병 의사: 챙 넓은 검은 모자, 하얀 새부리 가면에 초록빛 둥근 렌즈, 검은 가죽 코트, 허리에 초록 약병, 독 연기가 피어나는 향로 지팡이 (오른쪽)
4. 해골 병사: 녹슨 철모, 붉게 빛나는 눈, 찢어진 푸른 천, 녹슨 칼과 둥근 나무 방패 (왼쪽)
5. 가고일 (보스, 다른 캐릭터보다 크게): 웅크린 회보라색 석상 악마, 박쥐 날개, 굽은 뿔, 보라색으로 빛나는 눈, 등에 돌가시 (왼쪽)
6번 칸은 비워둠

[시트 B - 카드 그림과 유물] 가로 5칸 × 4줄, 정사각 아이콘
단검 / 메스 / 부채꼴로 편 트럼프 카드 / 보라색 가면무도회 가면 / 빨간 카지노 칩 더미
밀랍 봉인이 찍힌 양피지 문서 / 잉크가 떨어지는 깃펜 / 금테 손거울 / 초록 독이 든 둥근 플라스크 / 보라빛 연기 구름
핏방울 / 초록 눈빛의 해골 / 역병 의사 새부리 가면 / 빛나는 금 십자가 / 장대에 매단 붉은 깃발
세 줄기 할퀸 발톱 자국 / 금 별이 박힌 붉은 문장 방패 / 숫돌과 불꽃 / 금테 모래시계 / 약초가 꽂힌 가죽 주머니
```

받으면 저장할 파일명:
- 시트 A → `assets/chars/` gambler, forger, plague, skel, garg (`.webp`)
- 시트 B → `assets/cards/` dagger, scalpel, cards, mask, chip, scroll, quill, mirror, flask, smoke, drop, skull, beak, cross, banner, claw / `assets/relics/` crest, whet, glass, herb
