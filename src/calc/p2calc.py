# 微積分 P₂｜元語言考卷（題Quiz）：A4 直式雙欄、無色塊；只出考卷，正解串另存 .txt
import html, re, json, subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.environ.get("OUT", os.path.join(HERE, "out")); os.makedirs(OUT, exist_ok=True)
from p2data import S, CALC, ZONES, KEY
E = html.escape; L = "ABCDE"
FAM = {"F1": "差商定義", "F2": "鏈鎖前提", "F3": "變底變指", "F4": "隱微分", "F5": "均值定理", "F6": "法則邊界",
       "F7": "∞−∞", "F8": "1^∞", "F9": "臨界數", "F10": "極值", "F11": "單調", "F12": "凹性", "F13": "漸近線"}
TT = "F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13".split()
assert [s["族"] for s in S] == TT, "第 n 格的族要等於 TT 第 n 題的族"
assert len(KEY) == len(S)

# 正解（選項第一個）排到 KEY 指定的位置
for s, k in zip(S, KEY):
    ops = s["選"][:]; right = ops.pop(0); ops.insert(L.index(k), right); s["顯"] = ops; s["答"] = k

def dig(s):  # 錨點挖成 …：$…$ 整段換成文字 …；數式內片段換成 \cdots
    raw = s["題"]; shown = []
    for a in sorted(s["錨"], key=lambda a: raw.index(a)):
        assert a in raw, (s["n"], a)
        if a.startswith("$") or not a.startswith("\\") and "$" not in a and re.search(r"[一-鿿]", a):
            raw = raw.replace(a, "\x00", 1); shown.append(a)
        else:
            raw = raw.replace(a, r"{\,\cdots\,}", 1); shown.append("$" + a + "$")
    return raw, shown

pool = set()
def maths(t): return re.findall(r"\$(.+?)\$", t)
for s in S + CALC:
    d, shown = dig(s); s["挖"], s["示"] = d, shown
    for t in [d] + shown + s.get("顯", []): pool.update(maths(t))
pool = sorted(pool)
json.dump(pool, open("/tmp/p2in.json", "w"))
subprocess.run(["node", os.path.join(HERE, "katex_batch.js"), "/tmp/p2in.json", "/tmp/p2out.json"], check=True)
KX = dict(zip(pool, json.load(open("/tmp/p2out.json"))))
bad = [k for k, v in KX.items() if v.startswith("ERR")]; assert not bad, bad
def R(t):
    parts = re.split(r"\$(.+?)\$", t)
    return "".join(KX[p] if i % 2 else E(p).replace("\x00", "<b>…</b>") for i, p in enumerate(parts))

def qhtml(s, nc=False):
    tag = s["n"] if nc else f'{s["n"]:02d}'
    ops = "" if nc else '<div class="o">' + "".join(f"<span class=\"op\">{L[i]}) {R(x)}</span>" for i, x in enumerate(s["顯"])) + "</div>"
    return (f'<div class="q"><div class="t"><b>{tag}</b>　<b>題Quiz</b>｜{R(s["挖"])}</div>'
            f'<div class="c"><b>@題</b>("{E(s["讀"])}", [' + ", ".join(f'"{R(a)}"' for a in s["示"]) +
            f'], "{s["族"]} {FAM[s["族"]]}", "{E(s["母"])}")<br><b>def</b> 讀法(): <b>yield</b> {{"值": "□"}}</div>{ops}</div>')

B = []
for zid, name, a, b in ZONES:
    B.append(f'<div class="zh"># ─── 區 {zid}｜{name}｜for q in [Q{a:02d}–Q{b:02d}] ───</div>')
    B += [qhtml(s) for s in S if a <= s["n"] <= b]
B.append('<div class="zh"># ─── 計算｜寫出推導、臨界數與判定依據 ───</div>')
B += [qhtml(c, True) for c in CALC]
KCSS = "file://" + os.path.join(HERE, "node_modules/katex/dist/katex.min.css")
css = '''@page{size:A4;margin:7mm 7mm 8mm}body{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:14pt;margin:0 0 .6mm;border-bottom:1pt solid #000;padding-bottom:.6mm}.sub{font-size:8pt;margin-bottom:1mm;line-height:1.35}
.cols{column-count:2;column-gap:5mm;column-rule:.4pt solid #000}
.zh{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:8.2pt;border-top:.8pt solid #000;padding:.4mm 0;margin-top:1.2mm;break-after:avoid}
.q{break-inside:avoid;padding:2mm 0;font-size:9.8pt;line-height:1.35}
.t{font-family:"Noto Serif","Noto Serif CJK TC",serif}.t>b{font-family:"Noto Sans Mono","Noto Sans CJK TC"}
.c{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:8.3pt;margin-top:.5mm}
.o{font-size:9.6pt;margin-left:2mm;margin-top:.5mm}.o .op{margin-right:3.2mm;display:inline-block}
.katex{font-size:1.04em}.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{KCSS}"><style>{css}</style></head><body>'
     '<h1>微積分 P₂｜元語言考卷｜題Quiz｜選擇 20＋計算 2</h1>'
     '<div class="sub">母版 P₁ 7・TT 7・TSn 6，計算取自 TSn 計一、計二；第 n 格的族 ＝ TT 第 n 題的族，鎖沿公式鏈移一站。'
     '題幹錨點挖成 …（數式內為 ⋯），依序填回 @題 方括號裡的原字；答案位置是 _____。卷面不寫字：拍題、在計算紙上作答再拍照。</div>'
     f'<div class="cols">{"".join(B)}</div><div class="foot">微積分 P₂｜元語言考卷</div></body></html>')
open(f"{OUT}/calc_P2_quiz.html", "w").write(H)
subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=4000",
                "--no-pdf-header-footer", f"--print-to-pdf={OUT}/calc_P2_quiz.pdf", f"file://{OUT}/calc_P2_quiz.html"], capture_output=True)
print("頁數", re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f"{OUT}/calc_P2_quiz.pdf"], capture_output=True, text=True).stdout).group(1))

# 純文字：考卷＋（另存）正解串
T = ["微積分 P₂｜元語言考卷｜題Quiz｜選擇 20＋計算 2"]
for zid, name, a, b in ZONES:
    T += ["", f"# ─── 區 {zid}｜{name}｜for q in [Q{a:02d}–Q{b:02d}] ───"]
    for s in [x for x in S if a <= x["n"] <= b]:
        T += [f'{s["n"]:02d} 題Quiz｜' + s["挖"].replace("\x00", "…"),
              f'@題("{s["讀"]}", [' + ", ".join(f'"{a}"' for a in s["示"]) + f'], "{s["族"]}", "{s["母"]}")',
              'def 讀法(): yield {"值": "□"}', "  ".join(f"{L[i]}) {x}" for i, x in enumerate(s["顯"]))]
T += ["", "# ─── 計算 ───"]
for c in CALC:
    T += [f'{c["n"]} 題Quiz｜' + c["挖"].replace("\x00", "…"), f'@題("{c["讀"]}", [' + ", ".join(f'"{a}"' for a in c["示"]) + f'], "{c["族"]}", "{c["母"]}")',
          'def 讀法(): yield {"值": "□"}']
open(f"{OUT}/calc_P2_quiz.txt", "w").write("\n".join(T) + "\n")
open(f"{OUT}/calc_P2_key.txt", "w").write("微積分 P₂ 正解串（不印在考卷上）\n" + KEY + "\n" + "\n".join(f'{c["n"]}：{c["答"]}' for c in CALC) + "\n")
