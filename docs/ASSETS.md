# 아트 에셋

UI(숫자 타일, 카드 틀, 공격·방어 배지, 버튼, 피해 숫자)는 코드로 그리므로 생성하지 않음.

## 공통 스타일
2D 게임 아트, 슬레이 더 스파이어 같은 손그림 다크 판타지, 굵은 외곽선, 선명한 셀 셰이딩, 왼쪽 위 조명, 보라빛 어두운 색감.

## 현황 (전부 GPT 그림)

| 폴더 | 내용 | 원본 시트 (`assets/sheets/`) |
|---|---|---|
| `assets/chars/` | 기사(hero), 경비병, 도적, 점술사, 골렘, 철갑 기사, 암호 군주 | 시트 1 (흰 배경, `tools/cut_sheet.py`) |
| `assets/chars/` | 도박사, 위조범, 역병 의사, 해골 병사(skel), 가고일(garg) | `sheet5_chars2.png` (투명) |
| `assets/cards/` | sword hammer shield counter swap eye fang wall dice boot armor chest | `sheet3_card_art.png` |
| `assets/cards/` | dagger scalpel cards mask chip scroll quill mirror flask smoke drop skull beak cross banner claw | `sheet6_icons2.png` 위 4줄 중 16칸 |
| `assets/relics/` | lens abacus coin thorns chalice seven | `sheet4_relics_nodes.png` |
| `assets/relics/` | crest whet glass herb | `sheet6_icons2.png` 마지막 줄 4칸 |
| `assets/nodes/` | F E R T B (전투·엘리트·휴식·보물·보스) | `sheet4_relics_nodes.png` 아랫줄 |
| `assets/story/` | 프롤로그 p1~p4, 엔딩 end_knight·gambler·forger·plague | `sheet7_prologue.png`, `sheet9_endings.png` (불투명 2×2) |
| `assets/busts/` | 대사 초상화 hero gambler forger plague knight garg lord drill | `sheet8_busts.png` (투명 4×2) |
| `assets/chars/` | 훈련 교관(drill) | `sheet10_drill.png` (투명, 높이 470으로 줄임) |
| `assets/bg/` | hall(전투, 챕터마다 색조 필터) castle(타이틀) parchment(지도) campfire(휴식) | `sheet2_backgrounds.png` |

시트 1은 배경이 가짜 반투명 흰색이라 흰색 플러드필로 제거했고, 나머지는 진짜 투명 PNG라 격자로 자르기만 함(`python3 tools/cut_icons.py`, 옆 칸에서 넘어온 티끌은 자동 제거).

### 새 그림 넣는 법
- 투명 시트를 `assets/sheets/`에 넣고 `tools/cut_icons.py` 아래쪽에 한 줄 추가:
  - 아이콘: `grid('시트.png', [키, …], 'assets/cards', 192, 가로칸, 세로줄)` (유물은 `'assets/relics', 128`)
  - 캐릭터: `chars('시트.png', [키, …], 가로칸, 세로줄)` → 출력되는 가로·세로를 `index.html`의 `CH`에 적음
- 캐릭터 그림 규칙: 투명, 발끝이 이미지 하단, 플레이어는 오른쪽·적은 왼쪽을 봄.
- 카드는 `C[id].art`에 키, 유물은 `RL`에 항목 추가.

## GPT 프롬프트 양식 (새 시트 요청용)

```
게임 에셋 시트를 그려줘. 앞서 그린 그림들과 같은 화풍으로 통일해.

[공통 스타일]
2D 게임 아트, 슬레이 더 스파이어 같은 손그림 다크 판타지, 굵은 외곽선, 선명한 셀 셰이딩, 왼쪽 위 조명, 보라빛 어두운 색감.
진짜 투명 배경 PNG(체크무늬 그리지 마). 격자 칸마다 하나씩, 칸 사이 여백 넉넉히, 서로 겹치지 않게. 글자·라벨·워터마크 넣지 마. 칸 순서 꼭 지켜.

[캐릭터 시트] 가로 3칸 × 2줄. 전부 전신 옆모습, 발끝 높이를 똑같이 맞춤
1. (설명). 오른쪽을 봄   ← 플레이어
2. (설명). 왼쪽을 봄     ← 적
…

[아이콘 시트] 가로 5칸 × 4줄, 정사각 아이콘
1줄: (아이콘) / (아이콘) / …
```

## 이야기·튜토리얼용 그림 (적용 완료)

파일이 없으면 게임은 대신 그림을 씀(프롤로그는 기존 배경, 대사 초상화는 전신 그림 윗부분, 엔딩 그림은 생략). 다시 그릴 때 아래 프롬프트를 씀.

| 시트 파일명 (`assets/sheets/`) | 잘린 결과 | 쓰는 곳 |
|---|---|---|
| `sheet7_prologue.png` | `assets/story/p1~p4.webp` | 처음 '탑 오르기'를 누르면 나오는 프롤로그 4장면 |
| `sheet8_busts.png` | `assets/busts/hero gambler forger plague knight garg lord drill.webp` | 보스 등장 대사 상자의 초상화 |
| `sheet9_endings.png` | `assets/story/end_knight end_gambler end_forger end_plague.webp` | 탑 정복 화면 |
| `sheet10_drill.png` | `assets/chars/drill.webp` | 튜토리얼 상대 훈련 교관 (`CH.drill`) |

시트를 위 이름으로 넣고 `python3 tools/cut_icons.py`만 돌리면 잘림.

```
게임 에셋 4장을 순서대로 하나씩 그려줘. 한 장 그리면 바로 이어서 다음 장도 그려. 앞서 그린 캐릭터·배경과 같은 화풍, 같은 캐릭터 디자인으로 통일해.

[공통 스타일]
2D 게임 아트, 슬레이 더 스파이어 같은 손그림 다크 판타지, 굵은 외곽선, 선명한 셀 셰이딩, 왼쪽 위 조명, 보라빛 어두운 색감. 글자·라벨·말풍선·워터마크 넣지 마(1장 1번 칸의 떠다니는 숫자와 3장 3번 칸의 숫자 7만 예외). 칸 순서 꼭 지켜.

[1장 - 프롤로그 장면] 가로 2칸 × 2줄, 칸마다 16:9 가로 장면 하나, 칸 사이에 검은 여백. 불투명 배경
1. 해 질 녘 중세 판타지 왕국의 시장. 빵 가게와 종탑, 손가락으로 무언가를 세는 사람들. 하늘에 금빛으로 빛나는 숫자 1부터 10이 은은하게 떠 있음
2. 밤. 왕관과 흰 털 망토, 붉은 보석 지팡이의 암호 군주가 하늘의 금빛 숫자들을 지팡이로 빨아들이고, 숫자들이 비틀린 보라색 문양 벽돌로 변해 탑이 쌓여 올라감
3. 보름달 아래 우뚝 선 뒤틀린 첨탑. 층마다 삐뚤고 판자를 덧댄, 어딘가 어설프게 베낀 티가 나는 탑. 아래 마을 사람들이 손가락질하며 웃고 있음
4. 탑 정문 앞에 나란히 선 네 명의 뒷모습: 은빛 갑옷에 붉은 깃털 투구의 기사, 붉은 롱코트에 챙 넓은 모자의 도박사, 청록 후드의 위조범, 새부리 가면과 검은 모자의 역병 의사. 문틈으로 보라빛이 새어 나옴

[2장 - 대사용 초상화] 가로 4칸 × 2줄, 정사각 칸마다 가슴 위 상반신 하나, 정면에서 살짝 비스듬히. 진짜 투명 배경 PNG(체크무늬 그리지 마), 서로 겹치지 않게
1줄: 기사 / 도박사(능글맞은 미소) / 위조범(외눈 안경) / 역병 의사(새부리 가면)
2줄: 철갑 기사(앞서 그린 보스, 투구 틈의 매서운 눈) / 달의 가고일(보라색 눈, 돌 피부) / 암호 군주(거만한 미소) / 훈련 교관(흰 수염의 늙은 경비대장, 낡은 갈색 가죽 갑옷, 어깨에 목검)

[3장 - 엔딩 장면] 가로 2칸 × 2줄, 칸마다 16:9 가로 장면, 칸 사이 검은 여백, 불투명 배경, 따뜻한 새벽빛
1. 기사: 촛불 켠 기사단 회관에서 두꺼운 명부를 펼쳐 이름을 하나씩 짚으며 세는 기사, 안도한 표정
2. 도박사: 선술집 탁자에서 주사위 두 개를 굴려 환호하는 도박사, 문간에 험상궂은 빚쟁이들의 그림자
3. 위조범: 작업대에서 빛나는 금빛 숫자들을 창밖으로 날려 보내는 위조범, 다른 손에는 숫자 7 하나를 몰래 쥐고 있음
4. 역병 의사: 마을 약방에서 놋쇠 저울로 약을 정확히 다는 역병 의사, 창밖에 밝아 오는 새벽

[4장 - 훈련 교관 전신] 캐릭터 하나, 진짜 투명 배경 PNG. 전신 옆모습, 왼쪽을 봄. 흰 수염의 늙은 경비대장, 낡은 갈색 가죽 갑옷과 투구, 목검을 들고 가르치는 자세. 앞서 그린 경비병과 같은 크기·비율
```
