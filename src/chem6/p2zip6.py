# 普化 Ch6 P₂｜zip 卷：每區一組 zip（原題＋只換一個變數的雙胞胎），區 III 有 P–V 圖；印成偶數頁
import html, os, re, subprocess, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from p2ch6 import ZONES, S, NONCHOICE
from figs6 import FIGS
E = html.escape; L = "ABCDE"
SIGNED = {1, 4, 6, 7, 10, 13, 19, 22, 24, 26}; FOUR = {6, 10, 19, 26}
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def fmt(v, n):
    if abs(v) < 1e-9: s = "0"
    elif abs(v - round(v)) < 1e-9 and abs(v) < 1000 and n not in FOUR: s = f"{round(v):d}"
    else:
        sf = 4 if n in FOUR else 3
        if abs(v) >= 1e4 or (abs(v) >= 1000 and sf == 3):
            m, e = f"{v:.{sf-1}e}".split("e"); s = f"{m} × 10{str(int(e)).translate(SUP)}"
        else: s = f"{v:#.{sf}g}".rstrip(".")
    s = s.replace("-", "−")
    return "+" + s if n in SIGNED and v > 0 else s

# 雙胞胎：同一個讀法、同一條公式，只換一個變數（twin[原題號] = 改動）
TW = {
 5: dict(錨=["0.500 L", "405 J of work"], 題=lambda t: t.replace("304 J of work", "405 J of work"),
         選=[("405 / (101.3 * 1.50) + 0.500", None, "ΔV = 2.67 L；V末 = 3.17 L"), ("405 / (101.3 * 1.50)", "必要", "算完 ΔV 就停"), ("405 / 101.3 + 0.500", "必要", "漏除外壓"), ("405 / 1.50 + 0.500", "層級", "J 沒換成 L·atm")]),
 10: dict(錨=["2H₂(g) + O₂(g) → 2H₂O(g)", "−483.6 kJ"], 題=lambda t: t.replace("2H₂O(l)", "2H₂O(g)").replace("−571.6 kJ", "−483.6 kJ").replace("H₂O(l) is", "H₂O(g) is"),
          選=[("-483.6", "層級", "沒除以 2"), ("483.6 / 2", "方向", "號給反"), ("-483.6 * 2", "層級", "除 2 寫成乘 2"), ("-483.6 / 2", None, "生成式只生成 1 mol 水蒸氣")]),
 13: dict(錨=["expanded from V₁ = 2.0 L to V₂ = 6.0 L", "1.5 atm"], 題=lambda t: t.replace("compressed from V₁ = 6.0 L to V₂ = 2.0 L", "expanded from V₁ = 2.0 L to V₂ = 6.0 L"),
          選=[("-1.5 * (2.0 - 6.0) * 101.3", "方向", "ΔV 取負，照壓縮算"), ("-1.5 * (6.0 - 2.0) * 101.3", None, "ΔV = +4.0 L 所以 w < 0"), ("-1.5 * (6.0 - 2.0)", "層級", "L·atm 沒換成 J"), ("-1.0 * (6.0 - 2.0) * 101.3", "對象", "拿 1 atm 當外壓")]),
 17: dict(錨=["ΔH = −1.37 × 10³ kJ", "411 kJ"], 題=lambda t: t.replace("274 kJ", "411 kJ"),
          選=[("411 / 1370 * 46.07", None, "n = 0.300 mol"), ("411 / 1370", "必要", "停在 mol"), ("1370 / 411", "方向", "比值倒置"), ("1370 / 411 * 46.07", "方向", "比值倒置再乘 M")]),
 20: dict(錨=["30.0 mL of 0.200 M H₂SO₄", "70.0 mL of 0.200 M KOH"], 題=lambda t: t.replace("40.0 mL of 0.200 M KOH", "70.0 mL of 0.200 M KOH"),
          選=[("70.0 * 0.200 / 1000 * 111.6", "層級", "KOH 沒除以係數 2"), ("70.0 * 0.200 / 2 / 1000 * 111.6", "條件", "沒比限量，直接用 KOH"), ("min(30.0 * 0.200, 70.0 * 0.200 / 2) / 1000 * 111.6", None, "ξ = min(6.0, 7.0) mmol，這次 H₂SO₄ 限量"), ("min(30.0 * 0.200, 70.0 * 0.200 / 2) * 111.6", "層級", "mmol 沒換成 mol")]),
 25: dict(錨=["890 kJ/mol", "2.50 × 10³ kJ"], 題=lambda t: t.replace("1.00 × 10³ kJ", "2.50 × 10³ kJ"),
          選=[("2500 / 890 * 16.04", None, "n = 2.81 mol"), ("2500 / 890", "必要", "停在 mol"), ("890 / 2500 * 16.04", "方向", "比值倒置"), ("2500 / 890 * 16.04 / 1000", "層級", "多除了 1000")]),
}
items, zones = [], []
for zid, name, a, b in ZONES:
    seq = []
    for s in [x for x in S if a <= x["n"] <= b]:
        s = dict(s, 原=s["n"], 胎=False); seq.append(s)
        if s["n"] in TW:
            t = TW[s["n"]]; tw = dict(s, 錨=t["錨"], 題=t["題"](s["題"]), 選=t["選"], 胎=True, 母=s["母"] + "′")
            assert tw["題"] != s["題"]; seq.append(tw)
    zip_at = next(i for i, x in enumerate(seq) if x["原"] in TW and not x["胎"])
    seq = [seq[zip_at], seq[zip_at + 1]] + seq[:zip_at] + seq[zip_at + 2:]     # zip 兩題先印、緊接
    zones.append((zid, name, seq)); items += seq
for i, s in enumerate(items, 1): s["n"] = i
bad = []
for s in items:
    vals = [eval(e) for e, _, _ in s["選"]]
    s["顯"] = [f"{fmt(v, s['原'])} {s['單']}".strip() for v in vals]
    cor = [i for i, (_, t, _) in enumerate(s["選"]) if t is None]
    s["答"] = L[cor[0]]; s["值"] = s["顯"][cor[0]]
    if len(set(s["顯"])) != len(s["顯"]): bad.append((s["n"], s["顯"]))
    for a in s["錨"]:
        if a not in s["題"]: bad.append((s["n"], "錨不是字面", a))
assert not bad, bad
def dig(s):
    raw = s["題"]
    for a in sorted(s["錨"], key=lambda a: raw.index(a)): raw = raw.replace(a, "\x00", 1)
    return E(raw).replace("\x00", "<b>…</b>").replace("___", "_____"), sorted(s["錨"], key=lambda a: s["題"].index(a))
def qhtml(s, nc=False):
    st, order = dig(s); tag = s["n"] if nc else f"Q{s['n']:02d}"
    ops = "" if nc else '<div class="o">' + "".join(f"<span>{L[i]}) {E(x)}</span>" for i, x in enumerate(s["顯"])) + "</div>"
    return (f'<div class="q"><div class="t"><b>{tag}</b>　<b>題Quiz</b>｜{st}</div>'
            f'<div class="c"><b>@題</b>("{E(s["讀"])}", [' + ", ".join(f'"{E(a)}"' for a in order) + f'], "{s["面"]}", "{E(s["母"])}")<br>'
            f'<b>def</b> 讀法(): <b>yield</b> {{"值": "□"}}</div>{ops}</div>')
B, T = [], ["普化 Ch6 P₂ zip 卷｜元語言考卷｜題Quiz｜選擇 32＋非選 2", ""]
for zid, name, seq in zones:
    lst = ", ".join(f"Q{s['n']:02d}" for s in seq)
    B.append(f'<div class="zh"># ─── 區 {zid}｜{name}｜for q in [{lst}] ───</div>'); T.append(f"# ─── 區 {zid}｜{name}｜for q in [{lst}] ───")
    if zid == "III": B.append(f'<div class="fig">{FIGS["III"]}</div>'); T.append("# 圖：P_ext (atm)–V (L)")
    zl = f"# for A, B in zip([Q{seq[0]['n']:02d}], [Q{seq[1]['n']:02d}])：同機制、換一個變數"
    B.append(f'<div class="zp">{zl}</div>'); T.append(zl)
    for s in seq:
        B.append(qhtml(s)); st, order = dig(s)
        T += [f"Q{s['n']:02d} 題Quiz｜" + html.unescape(re.sub("<[^>]+>", "", st)),
              f'@題("{s["讀"]}", [' + ", ".join(f'"{a}"' for a in order) + f'], "{s["面"]}", "{s["母"]}")', 'def 讀法(): yield {"值": "□"}',
              "  ".join(f"{L[i]}) {x}" for i, x in enumerate(s["顯"]))]
B.append('<div class="zh"># ─── 非選｜寫出算式、終值、單位、正負號 ───</div>'); B += [qhtml(c, True) for c in NONCHOICE]
css = '''@page{size:A4;margin:7mm 7mm 8mm}body{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:12.5pt;margin:0 0 .6mm;border-bottom:1pt solid #000;padding-bottom:.6mm}.sub{font-size:7pt;margin-bottom:1mm}
.cols{column-count:2;column-gap:5mm;column-rule:.4pt solid #000}
.zh{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:7.3pt;border-top:.8pt solid #000;padding:.4mm 0;margin-top:1.2mm;break-after:avoid}
.zp{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-size:7pt;margin-top:.6mm;break-after:avoid}
.fig{break-after:avoid;margin:.5mm 0}
.q{break-inside:avoid;padding:1.6mm 0 2.2mm;font-size:8.6pt;line-height:1.3}
.t{font-family:"Noto Serif","Noto Serif CJK TC",serif}.t b{font-family:"Noto Sans Mono","Noto Sans CJK TC"}
.c{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:7.6pt}
.o{font-size:8.4pt;margin-left:2mm}.o span{margin-right:2.6mm;display:inline-block}
.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>'
     '<h1>普化 Ch6 P₂ zip 卷｜元語言考卷｜題Quiz｜選擇 32＋非選 2</h1>'
     '<div class="sub">每區一組 zip：兩題同一條公式、只換一個變數（母版號加 ′ 的是雙胞胎）。題幹錨點挖成 …，依序填回 @題 方括號裡的原字；答案位置是 _____；作答只寫在計算紙。'
     '常數：R = 8.314 J/mol·K = 0.08206 L·atm/mol·K｜1 L·atm = 101.3 J｜c(水) = 4.18 J/g·°C</div>'
     f'<div class="cols">{"".join(B)}</div><div class="foot">普化 Ch6 P₂ zip 卷｜元語言考卷</div></body></html>')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
hp, pp = os.path.join(OUT, "chem6_P2_zip_quiz.html"), os.path.join(OUT, "chem6_P2_zip_quiz.pdf")
for z in (1, 0.92, 1.08, 0.85, 1.16, 0.78):
    open(hp, "w").write(H.replace("</style>", f".cols{{zoom:{z}}}</style>", 1))
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pp}", "file://" + hp], capture_output=True)
    pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pp], capture_output=True, text=True).stdout).group(1))
    if pages % 2 == 0: break
os.remove(hp)
ans = "".join(s["答"] for s in items)
T += ["", "# 非選", *[f'{c["n"]} 題Quiz｜{c["題"]}' for c in NONCHOICE]]
open(os.path.join(OUT, "chem6_P2_zip_quiz.txt"), "w").write("\n".join(T) + "\n")
K = [f"Q{s['n']:02d} {s['答']}　{s['值']}　{s['母']}" for s in items] + [f'{c["n"]}　{c["答"]}' for c in NONCHOICE]
open(os.path.join(OUT, "chem6_P2_zip_key.txt"), "w").write("答案串 " + " ".join(ans[i:i+5] for i in range(0, len(ans), 5)) + "\n\n" + "\n".join(K) + "\n")
print("頁數", pages, "答案串", ans)
