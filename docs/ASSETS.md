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
