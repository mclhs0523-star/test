// 숫자결투 밸런스 시뮬레이터
// 사용법: node tools/sim.js [판수]
// index.html의 <script>를 __SIM 모드로 읽어 순수 로직만 실행한다.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const js = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
global.window = { __SIM: true };
global.document = { addEventListener() {}, getElementById() { return null; } };
eval(js);
const G = window.__G, card = G.card;
const N = +process.argv[2] || 2000;
let won = 0; const deaths = {};

for (let g = 0; g < N; g++) {
  G.newRun();
  for (let guard = 0; guard < 3000; guard++) {
    const S = G.S;
    if (S.scr === 'map') { const av = G.avail(); G.enterNode(av[Math.floor(Math.random() * av.length)]); continue; }
    if (S.scr === 'rest') {
      if (S.p.hp < S.p.max * .6) G.restHeal();
      else { const i = S.deck.findIndex(x => !x.endsWith('+')); i >= 0 ? G.upgrade(i) : G.restHeal(); }
      continue;
    }
    if (S.scr === 'treasure') { G.openChest(); S.scr = 'map'; continue; }
    if (S.scr === 'reward') { G.pickReward(0); continue; }
    if (S.scr !== 'battle') break;
    // 단순 휴리스틱 봇
    const maxE = Math.max(...S.en), minE = Math.min(...S.en), hi = S.pn.length - 1;
    const idx = ts => S.phand.findIndex(id => ts.includes(card(id).t));
    const known = S.showIntent ? card(S.ai.id) : null;
    let n, c;
    if (known && known.t === 'atk' && idx(['ctr']) >= 0) { n = 0; c = idx(['ctr']); }
    else if (S.pn[hi] > maxE && idx(['atk']) >= 0) { n = hi; c = idx(['atk']); }
    else if (S.pn[0] < minE && idx(['rev']) >= 0) { n = 0; c = idx(['rev']); }
    else if (S.pn[hi] > S.en[Math.floor(S.en.length / 2)] && idx(['atk']) >= 0) { n = hi; c = idx(['atk']); }
    else { n = 0; c = idx(['def', 'ctr', 'peek']); if (c < 0) c = 0; }
    S.selN = n; S.selC = c;
    const I = G.step();
    if (I.end === 'win') G.endFight(); else if (I.end === 'lose') S.scr = 'over';
  }
  const S = G.S;
  if (S.scr === 'won') won++;
  else { const k = `${S.row + 1}층 ${S.foe ? S.foe.name : '?'}`; deaths[k] = (deaths[k] || 0) + 1; }
}
console.log(`클리어율 ${(won / N * 100).toFixed(1)}% (${N}판)`);
console.log('사망 지점:');
Object.entries(deaths).sort((a, b) => b[1] - a[1]).forEach(([k, v]) => console.log(`  ${k}: ${v}`));
