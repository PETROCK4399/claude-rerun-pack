# 普化 Ch6 P₂｜zip 卷：每區一組 zip（原題＋只換一個變數的雙胞胎），區 III 有 P–V 圖；印成 2 頁（文字 6.9 pt）
import html, os, re, subprocess, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import p2layout as PL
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
    raw = PL.core(s["題"], s["錨"], s.get("核")); order = sorted(s["錨"], key=lambda a: raw.index(a))
    for a in order: raw = raw.replace(a, "\x00", 1)
    return E(raw).replace("\x00", "<b>…</b>"), order
def qitem(s, nc=False, zipped=False):
    st, order = dig(s); tag = s["n"] if nc else f"Q{s['n']:02d}"
    return PL.item(tag, s["讀"], order, (s["面"], s["母"]), st, html.unescape(re.sub("<[^>]+>", "", st)), E,
                   opts=None if nc else s["顯"], scene=s.get("場景"), zipped=zipped)
def qhtml(s, nc=False): return qitem(s, nc)[0]
B, T = [], ["普化 Ch6 P₂ zip 卷｜元語言考卷｜題Quiz｜選擇 32＋非選 2", ""]
for zid, name, seq in zones:
    lst = ", ".join(f"Q{s['n']:02d}" for s in seq)
    B.append(f'<div class="zh"># ─── 區 {zid}｜{name}｜for q in [{lst}] ───</div>'); T.append(f"# ─── 區 {zid}｜{name}｜for q in [{lst}] ───")
    if zid == "III": B.append(f'<div class="fig">{FIGS["III"]}</div>'); T.append("# 圖：P_ext (atm)–V (L)")
    zl = PL.zip_line(f"Q{seq[0]['n']:02d}", f"Q{seq[1]['n']:02d}", seq[0]["讀"]); zset = {seq[0]["n"], seq[1]["n"]}
    B.append(f'<div class="zp">{E(zl)}</div>'); T.append(zl)
    for s in seq:
        h, t = qitem(s, zipped=s["n"] in zset); B.append(h); T += t
B.append('<div class="zh"># ─── 非選｜寫出算式、終值、單位、正負號 ───</div>'); B += [qhtml(c, True) for c in NONCHOICE]
css = PL.CSS
H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>'
     '<h1>普化 Ch6 P₂ zip 卷｜元語言考卷｜題Quiz｜選擇 32＋非選 2</h1>'
     '<div class="sub">每區一組 zip：兩題同一條公式、只換一個變數（母版號加 ′ 的是雙胞胎）。' + PL.SUB +
     '常數：R = 8.314 J/mol·K = 0.08206 L·atm/mol·K｜1 L·atm = 101.3 J｜c(水) = 4.18 J/g·°C</div>'
     f'<div class="cols">{"".join(B)}</div><div class="foot">普化 Ch6 P₂ zip 卷｜元語言考卷</div></body></html>')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
pages = PL.print_pdf(H, OUT, "chem6_P2_zip_quiz")
ans = "".join(s["答"] for s in items)
T += ["", "# 非選"] + [l for c in NONCHOICE for l in qitem(c, True)[1]]
open(os.path.join(OUT, "chem6_P2_zip_quiz.txt"), "w").write("\n".join(T) + "\n")
K = [f"Q{s['n']:02d} {s['答']}　{s['值']}　{s['母']}" for s in items] + [f'{c["n"]}　{c["答"]}' for c in NONCHOICE]
open(os.path.join(OUT, "chem6_P2_zip_key.txt"), "w").write("答案串 " + " ".join(ans[i:i+5] for i in range(0, len(ans), 5)) + "\n\n" + "\n".join(K) + "\n")
print("頁數", pages, PL.page_note(pages), "答案串", ans)
