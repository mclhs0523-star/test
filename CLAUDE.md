# CLAUDE.md

이 저장소는 "숫자결투" 웹 게임 프로토타입입니다. 먼저 `HANDOFF.md`를 읽으세요.

- 게임 본체: `index.html` (단일 파일, 빌드 없음)
- 밸런스 시뮬레이터: `node tools/sim.js [판수]`
- 아트 계획과 GPT 프롬프트: `docs/ASSETS.md`
- 스크린샷: `docs/screenshots/`
- 폰트: `assets/fonts/` (라이선스·서브셋 방법은 그 폴더 README). 폰트 지정은 CSS 변수 `--fd`(제목·숫자) `--fu`(UI) `--ft`(설명문)로만 — `font-family`에 폰트 이름을 직접 쓰지 말 것
- GPT 아트 원본 시트: `assets/sheets/` (자르기 전)

작업 규칙
- 게임 로직(`resolve`, `step`, `planAI` 등)은 DOM을 건드리지 않는 순수 함수로 유지. 연출은 `resolve`가 만드는 이벤트 배열을 `fx()`가 재생하는 구조를 지킬 것.
- 규칙·수치를 바꾸면 `node tools/sim.js`로 클리어율 변화를 확인하고 결과를 커밋 메시지에 적을 것.
- 폰 세로(390×844)와 데스크톱(1280×800) 둘 다에서 레이아웃 확인.
- UI 텍스트는 한국어.
