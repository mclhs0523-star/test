// 대전 동기화 검사: 방장·손님 두 사람의 계산이 끝까지 똑같은지 확인하고, 영웅 조합별 승률을 보여 준다.
// 사용법: node tools/vs_check.js [판수]
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const js = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
global.window = { __SIM: true };
global.document = { addEventListener() {}, getElementById() { return null; } };
eval(js);
const G = window.__G, H = Object.keys(G.HEROES), N = +process.argv[2] || 300;
// 화면마다 다른 필드(선택 중인 것, 누가 손님인지)는 빼고 비교
const canon = s => JSON.stringify({ ...s, vs: { ...s.vs, g: 0 }, ai: 0, lock: 0, selN: 0, selC: 0, showIntent: 0 });
const pickFor = s => { // 화면 기준 내 선택: 평가 함수로 고르되 약간 무작위
  let best = null, bv = -1e9;
  s.pn.forEach(n => s.phand.forEach((id, c) => { const v = G.evalPlay('p', n, id, s.en, null) + Math.random() * 6; if (v > bv) { bv = v; best = { n, c }; } }));
  return best;
};
let bad = 0, turns = 0; const win = {};
for (let i = 0; i < N; i++) {
  const hh = H[i % 4], gh = H[(i >> 2) % 4], seed = (Math.random() * 2 ** 32) | 0;
  G.vsStart(seed, hh, gh); let A = G.S; G.vsStart(seed, hh, gh); let B = G.mirror(G.S);
  if (canon(A) !== canon(G.mirror(B))) { bad++; continue; }
  for (let t = 0; t < 200; t++) {
    G.S = A; const ap = pickFor(A); G.S = B; const bp = pickFor(B);
    G.S = A; const IA = G.vsStep(ap, bp); A = G.S;
    G.S = B; const IB = G.vsStep(bp, ap); B = G.S; turns++;
    if (canon(A) !== canon(G.mirror(B)) || IA.end !== ({ win: 'lose', lose: 'win' }[IB.end] || IB.end) || IA.R.ev.length !== IB.R.ev.length) { bad++; console.log('어긋남', hh, gh, 't', t); break; }
    if (IA.end) { const k = hh + ' 대 ' + gh; win[k] = win[k] || [0, 0, 0]; win[k][IA.end === 'win' ? 0 : IA.end === 'lose' ? 1 : 2]++; break; }
  }
}
console.log(`${N}판, ${turns}턴 동기화 ${bad ? bad + '판 어긋남' : '모두 일치'}`);
for (const [k, [w, l, d]] of Object.entries(win)) console.log(`  ${k}: 방장 ${w}승 ${l}패 ${d}무, 평균 ${(turns / N).toFixed(1)}턴`);
