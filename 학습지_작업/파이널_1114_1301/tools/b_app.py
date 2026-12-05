# 적용문제 조판: python3 -I b_app.py 내용.json 작업폴더
import sys, os, json, html
WD = os.path.abspath(sys.argv[2]); sys.path.insert(0, WD)
import sheet as S
C = json.load(open(sys.argv[1], encoding="utf-8"))
S.setup(WD)
inl = S.inl; CIRC = S.CIRC

def box(b):
    out = []
    for blk in b:
        k = blk["k"]
        if k == "p": out.append(f'<p>{inl(blk["t"])}</p>')
        elif k == "li": out.append("".join(f'<p class="li"><span class="lk">{a}.</span>{inl(t)}</p>' for a, t in blk["items"]))
        elif k == "table":
            t = '<table class="dt"><tr>' + "".join(f"<th>{inl(h)}</th>" for h in blk["head"]) + "</tr>"
            for r in blk["rows"]: t += "<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</table>")
        elif k == "note": out.append(f'<p class="note">{inl(blk["t"])}</p>')
    return f'<div class="bogi"><div class="bl"><span>&lt;보기&gt;</span></div>{"".join(out)}</div>'

N = len(C["questions"])
head = f'<div class="sethead"><span class="st">{html.escape(C["title"])}</span></div><p class="src">{html.escape(C["source"])}</p>'
q = [f'<section>{head}<div class="two"><p class="qset">[1~{N}] 다음 글을 읽고 물음에 답하시오.</p><div class="pbox">']
for para in C["passage"]: q.append(f'<p class="pp">{inl(para)}</p>')
q.append('</div><div class="qgap"></div>')
for n, x in enumerate(C["questions"], 1):
    q.append(f'<div class="q"><p class="stem"><span class="qn">{n}.</span>{inl(x["stem"])} [{x["pts"]}점]</p>')
    if x.get("box"): q.append(box(x["box"]))
    short = all(len(o) <= 12 for o in x["opts"])
    q.append('<div class="opts%s">' % (" short" if short else ""))
    for j, o in enumerate(x["opts"]): q.append(f'<p class="op"><span class="c">{CIRC[j]}</span>{inl(o)}</p>')
    q.append("</div></div>")
q.append("</div></section>")
body = "\n".join(q)

Q = C["questions"]
qg = "<tr>" + "".join(f"<th>{i}</th>" for i in range(1, N + 1)) + "</tr><tr>" + "".join(f"<td>{CIRC[x['ans']-1]}</td>" for x in Q) + "</tr>"
ex = "".join(f'<div class="ex"><p class="exh"><span class="qn">{n}.</span>정답 {CIRC[x["ans"]-1]} <span class="tg">{html.escape(x["trap"])}</span></p>' + "".join(f"<p>{inl(e)}</p>" for e in x["exp"]) + "</div>" for n, x in enumerate(Q, 1))
nt = ""
if C.get("notes"):
    G = [f'<div class="ng"><p class="ngh">{html.escape(g["h"])}</p>' + "".join(f'<p class="ni">{inl(t)}</p>' for t in g["items"]) + "</div>" for g in C["notes"]]
    h = (len(G) + 1) // 2
    nt = '<div class="ntb"><p class="nth">지문 속 숨은 디테일</p><div class="ngrid"><div>' + "".join(G[:h]) + "</div><div>" + "".join(G[h:]) + "</div></div></div>"
ans = f'<section>{head}<div class="anshead"><h2>정답과 해설</h2></div><table class="qg">{qg}</table>{nt}<div class="two" style="margin-top:5mm">{ex}</div></section>'

extra = '''.src{font-family:"Lab";font-size:8.6pt;margin:-4mm 0 5mm 1mm;}
.pbox{border:.6pt solid #000;padding:2.4mm 2.6mm;}
.ex p{margin-bottom:1mm;}
.tg{font-weight:400;font-size:8.2pt;border:.5pt solid #000;padding:0 1.2mm;margin-left:1.5mm;}
.bogi .dt{margin:1.2mm 0 1.6mm;}
.ntb{border:.6pt solid #000;padding:2.4mm 3mm;margin-top:5mm;}
.nth{font-weight:700;font-size:10pt;margin-bottom:1.6mm;}
.ngrid{display:grid;grid-template-columns:1fr 1fr;column-gap:6mm;}
.ng{margin-bottom:1.6mm;}
.ngh{font-weight:700;font-size:8.8pt;margin-bottom:.6mm;}
.ni{font-size:8.4pt;padding-left:2.6mm;text-indent:-2.6mm;margin-bottom:.5mm;}
.ni::before{content:'· ';}
'''
CS = S.css(body + ans) + extra
name = S.safe(C["title"])
with S.Renderer() as R:
    p1 = R.pdf(body, CS); p2 = R.pdf(ans, CS)
for pf, suf in ((p1, ""), (p2, "_정답")):
    out = os.path.join(WD, "out", name + suf + ".pdf")
    n = S.stamp([pf], out, C["title"] + suf.replace("_", " "))
    print(out, n, "쪽")
for f in os.listdir(WD):
    if f.startswith("_r") and f[2:5].isdigit(): os.remove(os.path.join(WD, f))
