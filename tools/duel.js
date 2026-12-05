// 1:1 전투 진단: 캐릭터마다 시작 덱으로 각 적과 N번 싸워 평균 잃은 체력을 표로 출력 (적 수치 조정용)
// 사용법: node tools/duel.js [판수] [적,적,...]     예) node tools/duel.js 300 guard,knight,lord
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const js = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
global.window = { __SIM: true };
global.document = { addEventListener() {}, getElementById() { return null; } };
eval(js);
const G = window.__G, card = G.card, N = +process.argv[2] || 300;
const foes = process.argv[3] ? process.argv[3].split(',') : ['guard', 'skel', 'rogue', 'golem', 'knight', 'seer', 'shade', 'boneknight', 'crystal', 'garg', 'zealot', 'royal', 'imp', 'black', 'lord'];
console.log(['', ...foes].join('\t'));
for (const h of Object.keys(G.HEROES)) {
  const row = [G.HEROES[h].n];
  for (const f of foes) {
    let lost = 0;
    for (let g = 0; g < N; g++) {
      G.newRun(h); const S = G.S; S.p.hp = S.p.max = 999;   // 죽지 않게 하고 잃은 체력만 잼
      G.fight(f, 2, 'F');                                     // 지도 3번째 줄 적과 같은 체력
      for (let t = 0; t < 200 && S.scr === 'battle'; t++) {
        const known = S.showIntent ? card(S.ai.id) : null; let best = null, bv = -1e9;
        S.pn.forEach((n, i) => S.phand.forEach((id, j) => { const v = G.evalPlay('p', n, id, S.en, known) + (Math.random() - .5) * 1.5; if (v > bv) { bv = v; best = [i, j]; } }));
        S.selN = best[0]; S.selC = best[1]; if (G.step().end) break;
      }
      lost += 999 - G.S.p.hp;
    }
    row.push((lost / N).toFixed(1));
  }
  console.log(row.join('\t'));
}
