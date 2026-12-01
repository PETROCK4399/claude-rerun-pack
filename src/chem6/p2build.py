# 普化 Ch6 P₂：驗收 ⇒ 元語言考卷（題Quiz，2 頁）＋錯誤預測答案本
import html, re, subprocess, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.environ.get("OUT", os.path.join(HERE, "out")); P2 = os.path.join(OUT, "p2"); os.makedirs(P2, exist_ok=True)
from p2ch6 import TRACE, ZONES, S, NONCHOICE
from figs6 import FIGS
E = html.escape; L = "ABCDE"
RING = {"對象", "方向", "層級", "條件", "必要", "手誤"}
SIGNED = {1, 4, 6, 7, 10, 13, 19, 22, 24, 26}
FOUR = {6, 10, 19, 26}
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")

def fmt(v, n):
    if abs(v) < 1e-9: s = "0"
    elif abs(v - round(v)) < 1e-9 and abs(v) < 1000 and n not in FOUR: s = f"{round(v):d}"
    else:
        sf = 4 if n in FOUR else 3
        if abs(v) >= 1e4 or (abs(v) >= 1000 and sf == 3):
            m, e = f"{v:.{sf-1}e}".split("e"); s = f"{m} × 10{str(int(e)).translate(SUP)}"
        else:
            s = f"{v:#.{sf}g}".rstrip(".")
    s = s.replace("-", "−")
    if n in SIGNED and v > 0: s = "+" + s
    return s

bad = []
for s in S:
    n = s["n"]; want = TRACE[n - 1]
    vals = [eval(e) for e, _, _ in s["選"]]
    s["顯"] = [f"{fmt(v, n)} {s['單']}".strip() for v in vals]
    cor = [i for i, (_, t, _) in enumerate(s["選"]) if t is None]
    if len(cor) != 1: bad.append((n, "正解不只一個")); continue
    s["答"] = L[cor[0]]; s["值"] = s["顯"][cor[0]]
    if s["答"] != want: bad.append((n, f"正解在 {s['答']}，串要 {want}"))
    if want == "E" and len(s["選"]) != 5: bad.append((n, "E 格要五個選項"))
    if len(set(s["顯"])) != len(s["顯"]): bad.append((n, f"卷面選項重複 {s['顯']}"))
    for _, t, _ in s["選"]:
        if t and t not in RING: bad.append((n, f"⚑ {t} 不在契約環"))
    if s["題"].count("___") != 1: bad.append((n, "答案位置不是一個"))
    for a in s["錨"]:
        if a not in s["題"]: bad.append((n, f"錨不是字面：{a}"))
    if not any(k in s["讀"] for k in ["何", "哪", "幾", "多少", "什麼", "怎麼", "要不要", "是正", "誰"]): bad.append((n, "讀法不是問法"))
for c in NONCHOICE:
    v = eval(c["式"]); a = float(re.sub(r"[^0-9.\-−+]", "", c["答"]).replace("−", "-"))
    if abs(v - a) > 0.01 * abs(a): bad.append((c["n"], f"式 {v:.4g} ≠ 答 {a}"))
    for x in c["錨"]:
        if x not in c["題"]: bad.append((c["n"], f"錨不是字面：{x}"))
for b in bad: print("駁回", *b)
if bad: sys.exit(1)
ans = "".join(s["答"] for s in S)
print("andOnlyIf：26＋2 題全過；正解串 == 實考作答串：", ans == TRACE)

def dig(s):
    raw = s["題"]
    order = sorted(s["錨"], key=lambda a: raw.index(a))
    for a in order: raw = raw.replace(a, "\x00", 1)
    return E(raw).replace("\x00", "<b>…</b>").replace("___", "_____"), order

# ── 元語言考卷 ──
def qhtml(s, nc=False):
    st, order = dig(s)
    tag = s["n"] if nc else f"{s['n']:02d}"
    ops = "" if nc else '<div class="o">' + "".join(f"<span>{L[i]}) {E(x)}</span>" for i, x in enumerate(s["顯"])) + "</div>"
    return (f'<div class="q"><div class="t"><b>{tag}</b>　<b>題Quiz</b>｜{st}</div>'
            f'<div class="c"><b>@題</b>("{E(s["讀"])}", [' + ", ".join(f'"{E(a)}"' for a in order) + f'], "{s["面"]}", "{s["母"]}")<br>'
            f'<b>def</b> 讀法(): <b>yield</b> {{"值": "□"}}</div>{ops}</div>')
B = []
for zid, name, a, b in ZONES:
    B.append(f'<div class="zh"># ─── 區 {zid}｜{name}｜for q in [Q{a:02d}–Q{b:02d}] ───</div>')
    if zid == "III": B.append(f'<div class="fig">{FIGS["III"]}</div>')
    B += [qhtml(s) for s in S if a <= s["n"] <= b]
B.append('<div class="zh"># ─── 非選｜zip 放大題｜寫出算式、終值、單位、正負號 ───</div>')
B += [qhtml(c, True) for c in NONCHOICE]
css = '''@page{size:A4;margin:7mm 7mm 8mm}body{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:12.5pt;margin:0 0 .6mm;border-bottom:1pt solid #000;padding-bottom:.6mm}.sub{font-size:7pt;margin-bottom:1mm}
.cols{column-count:2;column-gap:5mm;column-rule:.4pt solid #000}
.zh{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:7.3pt;border-top:.8pt solid #000;padding:.4mm 0;margin-top:1.2mm;break-after:avoid}
.fig{break-after:avoid;margin:.5mm 0}
.q{break-inside:avoid;padding:1.1mm 0;font-size:8.4pt;line-height:1.25}
.t{font-family:"Noto Serif","Noto Serif CJK TC",serif}.t b{font-family:"Noto Sans Mono","Noto Sans CJK TC"}
.c{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:7.6pt}
.o{font-size:8.2pt;margin-left:2mm}.o span{margin-right:2.6mm;display:inline-block}
.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>'
     '<h1>普化 Ch6 P₂｜元語言考卷｜題Quiz｜選擇 26＋非選 2</h1>'
     '<div class="sub">母版 P₁ 9・TTa 9・TSn 8，非選取自 P₁ II-1、II-2；第 n 格取自指定母版一題，鎖沿公式鏈移一站。題幹錨點挖成 …，依序填回 @題 方括號裡的原字；答案位置是 _____。'
     '常數：R = 8.314 J/mol·K = 0.08206 L·atm/mol·K｜1 L·atm = 101.3 J｜c(水) = 4.18 J/g·°C</div>'
     f'<div class="cols">{"".join(B)}</div><div class="foot">普化 Ch6 P₂｜元語言考卷</div></body></html>')
open(f"{P2}/quiz.html", "w").write(H)

# ── 錯誤預測答案本 ──
def pretty(e): return e.replace("**", "^").replace("*", " × ").replace("/", " ÷ ").replace("-", "−").replace("e3", " × 10³")
A = []
for zid, name, a, b in ZONES:
    A.append(f'<div class="zh"># ══ 區 {zid}｜{name}｜Q{a:02d}–Q{b:02d} ══　串 = "{TRACE[a-1:b]}"</div>')
    for s in [x for x in S if a <= x["n"] <= b]:
        n = s["n"]; _, order = dig(s)
        lines = [f'<b>@題</b>("P₂ Q{n:02d}", [' + ", ".join(f'"{E(x)}"' for x in order) + f'], 單選, "{E(s["讀"])}")',
                 f'<b>def</b> P2_Q{n:02d}(): <b>return</b> {{"值": "{E(s["值"])}", "答": "{s["答"]}"}}',
                 f'出題碼｜{s["母"]} 鎖「{E(s["鎖"])}」 ≙ 新鎖：{E(s["新"])}']
        for i, (e, t, why) in enumerate(s["選"]):
            if t: lines.append(f'⚑ 選 {L[i]} = {t}（{E(why)}）　› 刪去 {E(s["顯"][i])}　≙ {E(pretty(e))}')
        ci = L.index(s["答"]); e = s["選"][ci][0]
        lines.append(f'+ 式 = {E(pretty(e))}　≙ {E(s["選"][ci][2])}')
        lines.append(f'+ ∴ 作答 ≙ {s["答"]}　{E(s["值"])}')
        A.append('<div class="a">' + "".join(f"<div>{x}</div>" for x in lines) + "</div>")
A.append('<div class="zh"># ══ 非選｜zip 放大題 ══</div>')
for c in NONCHOICE:
    _, order = dig(c)
    lines = [f'<b>@題</b>("P₂ {c["n"]}", [' + ", ".join(f'"{E(x)}"' for x in order) + f'], 非選, "{E(c["讀"])}")',
             f'<b>def</b> P2_{c["n"].replace("-", "_")}(): <b>return</b> {{"值": "{E(c["答"])}"}}',
             f'出題碼｜{c["母"]} 鎖「{E(c["鎖"])}」 ≙ 新鎖：{E(c["新"])}',
             f'⚑ 預測錯配 = {c["旗"]}（{E(c["由"])}）',
             f'+ 式 = {E(pretty(c["式"]))}', f'+ ∴ {E(c["答"])}']
    A.append('<div class="a">' + "".join(f"<div>{x}</div>" for x in lines) + "</div>")
css2 = '''@page{size:A4;margin:8mm 9mm 9mm}body{margin:0;font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:6.9pt;line-height:1.45;color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:12pt;margin:0 0 1mm;border-bottom:1pt solid #000}
.zh{font-weight:700;border-top:.8pt solid #000;margin-top:1.4mm;padding-top:.4mm;break-after:avoid}
.a{break-inside:avoid;margin:1.6mm 0 2.4mm}.a div:not(:first-child){padding-left:2em}.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
open(f"{P2}/ans.html", "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css2}</style></head><body>'
    '<h1>普化 Ch6 P₂｜錯誤預測答案本｜Claude 作答三份母版的第一輪</h1>' + "".join(A) + '<div class="foot">普化 Ch6 P₂｜錯誤預測答案本</div></body></html>')

for src, dst in [("quiz", "Ch6_P2_quiz"), ("ans", "Ch6_P2_answers")]:
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={P2}/{dst}.pdf", f"{P2}/{src}.html"], capture_output=True)
    print(dst, re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f"{P2}/{dst}.pdf"], capture_output=True, text=True).stdout).group(1), "頁")

# 純文字
T = ["普化 Ch6 P₂｜元語言考卷｜題Quiz｜選擇 26＋非選 2"]
for zid, name, a, b in ZONES:
    T.append(f"\n# ─── 區 {zid}｜{name}｜for q in [Q{a:02d}–Q{b:02d}] ───")
    for s in [x for x in S if a <= x["n"] <= b]:
        st, order = dig(s)
        T += [f'{s["n"]:02d} 題Quiz｜' + re.sub(r"<[^>]+>", "", html.unescape(st)),
              f'@題("{s["讀"]}", [' + ", ".join(f'"{x}"' for x in order) + f'], "{s["面"]}", "{s["母"]}")',
              'def 讀法(): yield {"值": "□"}', "  ".join(f"{L[i]}) {x}" for i, x in enumerate(s["顯"]))]
T.append("\n# ─── 非選 ───")
for c in NONCHOICE:
    st, order = dig(c)
    T += [f'{c["n"]} 題Quiz｜' + re.sub(r"<[^>]+>", "", html.unescape(st)), f'@題("{c["讀"]}", [' + ", ".join(f'"{x}"' for x in order) + f'], "{c["面"]}", "{c["母"]}")']
open(f"{P2}/Ch6_P2_quiz.txt", "w").write("\n".join(T))

# 答案本純文字（check.py 讀這份）
T = ["普化 Ch6 P₂｜錯誤預測答案本", f"正解串 {TRACE[:10]} {TRACE[10:20]} {TRACE[20:]}"]
for zid, name, a, b in ZONES:
    T.append(f'# ══ 區 {zid}｜{name}｜Q{a:02d}–Q{b:02d} ══　串 = "{TRACE[a-1:b]}"')
    for s in [x for x in S if a <= x["n"] <= b]:
        n = s["n"]; _, order = dig(s)
        T.append(f'@題("P₂ Q{n:02d}", [' + ", ".join(f'"{x}"' for x in order) + f'], 單選, "{s["讀"]}")')
        T.append(f'def P2_Q{n:02d}(): return {{"值": "{s["值"]}", "答": "{s["答"]}"}}')
        T.append(f' 出題碼｜{s["母"]} 鎖「{s["鎖"]}」 ≙ 新鎖：{s["新"]}')
        for i, (e, t, why) in enumerate(s["選"]):
            if t: T.append(f' ⚑ 選 {L[i]} = {t}（{why}）　› 刪去 {s["顯"][i]}　≙ {pretty(e)}')
        ci = L.index(s["答"])
        T.append(f' + 式 = {pretty(s["選"][ci][0])}　≙ {s["選"][ci][2]}')
        T.append(f' + ∴ 作答 ≙ {s["答"]}　{s["值"]}')
T.append("# ══ 非選 ══")
for c in NONCHOICE:
    _, order = dig(c)
    T += [f'@題("P₂ {c["n"]}", [' + ", ".join(f'"{x}"' for x in order) + f'], 非選, "{c["讀"]}")',
          f'def P2_{c["n"].replace("-", "_")}(): return {{"值": "{c["答"]}"}}',
          f' 出題碼｜{c["母"]} 鎖「{c["鎖"]}」 ≙ 新鎖：{c["新"]}',
          f' ⚑ 預測錯配 = {c["旗"]}（{c["由"]}）', f' + 式 = {pretty(c["式"])}', f' + ∴ {c["答"]}']
open(f"{P2}/Ch6_P2_answers.txt", "w").write("\n".join(T))
