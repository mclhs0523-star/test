// 숫자결투 밸런스 시뮬레이터
// 사용법: node tools/sim.js [판수] [캐릭터]     예) node tools/sim.js 2000   /   node tools/sim.js 1000 gambler
// index.html의 <script>를 __SIM 모드로 읽어 순수 로직만 실행한다.
// 봇은 적 AI와 같은 평가 함수(evalPlay)로 숫자·카드를 고르고, 렌즈·간파로 적 행동이 보이면 그 정보도 쓴다.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const js = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
global.window = { __SIM: true };
global.document = { addEventListener() {}, getElementById() { return null; } };
eval(js);
const G = window.__G, card = G.card;
const N = +process.argv[2] || 2000;
const heroes = process.argv[3] ? [process.argv[3]] : Object.keys(G.HEROES);
const NOISE = 1.5;
const score = id => { const c = card(id), x = c.x; return c.a + c.d * .8 + Object.keys(x).length * 2 + (G.C[id.replace('+', '')].r === 2 ? 2 : 0) + Math.random() * 3; };

for (const h of heroes) {
  let won = 0, chSum = 0; const deaths = {}, chWon = [0, 0, 0];
  for (let g = 0; g < N; g++) {
    G.newRun(h);
    for (let guard = 0; guard < 6000; guard++) {
      const S = G.S;
      if (S.scr === 'map') { const av = G.avail(); G.enterNode(av[Math.floor(Math.random() * av.length)]); continue; }
      if (S.scr === 'rest') {
        if (S.p.hp < S.p.max * .6) G.restHeal();
        else { let i = S.deck.findIndex(x => !x.endsWith('+') && G.C[x].r > 0); if (i < 0) i = S.deck.findIndex(x => !x.endsWith('+')); i >= 0 ? G.upgrade(i) : G.restHeal(); }
        continue;
      }
      if (S.scr === 'treasure') { G.openChest(); S.scr = 'map'; continue; }
      if (S.scr === 'reward') { const c = S.rw.cards; let bi = 0; c.forEach((id, i) => { if (score(id) > score(c[bi])) bi = i; }); G.pickReward(bi); continue; }
      if (S.scr === 'chapter') { chWon[S.ch]++; G.nextChapter(); continue; }
      if (S.scr !== 'battle') break;
      const known = S.showIntent ? card(S.ai.id) : null;
      let best = null, bv = -1e9;
      S.pn.forEach((n, i) => S.phand.forEach((id, j) => { const v = G.evalPlay('p', n, id, S.en, known) + (Math.random() - .5) * NOISE; if (v > bv) { bv = v; best = [i, j]; } }));
      S.selN = best[0]; S.selC = best[1];
      const I = G.step();
      if (I.end === 'win') G.endFight(); else if (I.end === 'lose') S.scr = 'over';
    }
    const S = G.S;
    chSum += S.ch;
    if (S.scr === 'won') { won++; chWon[2]++; }
    else { const k = `${S.ch + 1}장 ${S.foe ? S.foe.name : '?'}`; deaths[k] = (deaths[k] || 0) + 1; }
  }
  console.log(`[${G.HEROES[h].n}] 클리어율 ${(won / N * 100).toFixed(1)}% (${N}판) · 1장 돌파 ${(chWon[0] / N * 100).toFixed(0)}% · 2장 돌파 ${(chWon[1] / N * 100).toFixed(0)}%`);
  console.log('  사망 상위: ' + Object.entries(deaths).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([k, v]) => `${k} ${v}`).join(' · '));
}
