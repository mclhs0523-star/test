# CLAUDE.md

이 저장소는 "짭더스" 웹 게임 프로토타입입니다(예전 이름 숫자결투). 먼저 `HANDOFF.md`를 읽으세요.

- 게임 본체: `index.html` (단일 파일, 빌드 없음)
- 밸런스 시뮬레이터: `node tools/sim.js [판수] [캐릭터]`, 적 수치 진단: `node tools/duel.js [판수] [적,적]`, 대전 동기화 검사: `node tools/vs_check.js`
- 아트 현황·추가 방법·GPT 프롬프트 양식: `docs/ASSETS.md` (그림은 전부 GPT 그림, `assets/chars|cards|relics|nodes|bg`)
- 스크린샷: `docs/screenshots/`
- 폰트: `assets/fonts/` (라이선스·서브셋 방법은 그 폴더 README). 폰트 지정은 CSS 변수 `--fd`(제목·숫자) `--fu`(UI) `--ft`(설명문)로만 — `font-family`에 폰트 이름을 직접 쓰지 말 것
- GPT 아트 원본 시트: `assets/sheets/` (자르기 전). 자르는 스크립트: `tools/cut_sheet.py`(흰 배경 캐릭터), `tools/cut_icons.py`(투명 아이콘·배경)

작업 규칙
- 게임 로직(`resolve`, `step`, `planAI` 등)은 DOM을 건드리지 않는 순수 함수로 유지. 연출은 `resolve`가 만드는 이벤트 배열을 `fx()`가 재생하는 구조를 지킬 것.
- 규칙·수치를 바꾸면 `node tools/sim.js`로 클리어율 변화를 확인하고 결과를 커밋 메시지에 적을 것.
- 폰 세로(390×844)와 데스크톱(1280×800) 둘 다에서 레이아웃 확인.
- UI 텍스트는 한국어. 폰트 서브셋에 없는 기호(예: `−`)는 쓰지 말 것.
- 게임 로직의 난수는 `rnd()`/`shuf`/`pick`/`rint`만 쓸 것(대전 동기화). 로직을 바꾸면 `node tools/vs_check.js`로 어긋나지 않는지 확인.
- 카드는 캐릭터마다 전부 다르게(`HEROES[*].deck/pool`). 새 특수 속성은 `KW` + `resolve` + `evalPlay`에 같이 넣을 것.
