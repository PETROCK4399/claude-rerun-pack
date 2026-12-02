# 微積分 P₂｜元語言考卷（題Quiz，全非選）：讀一張卷的 JSON，印成 A4 直式雙欄 PDF；每題掛 0–4 行通式；無色塊、無淡灰線
# 用法：python3 p2calc.py 卷.json 輸出資料夾 [檔名]
import html, re, json, subprocess, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
FAM = {"F1": "差商定義", "F2": "鏈鎖前提", "F3": "變底變指", "F4": "隱微分", "F5": "均值定理", "F6": "法則邊界",
       "F7": "∞−∞", "F8": "1^∞", "F9": "臨界數", "F10": "極值", "F11": "單調", "F12": "凹性", "F13": "漸近線"}

def tag(s): return s["n"] if isinstance(s["n"], str) else f'{s["n"]:02d}'
def maths(t): return re.findall(r"\$(.+?)\$", t)

def dig(s):  # 錨點挖成 …：$…$ 整段或含中文的字換成 …；數式內片段換成 ⋯
    raw = s["題"]; shown = []
    for a in sorted(s["錨"], key=lambda a: raw.index(a)):
        if a.startswith("$") or re.search(r"[一-鿿]", a):
            raw = raw.replace(a, "\x00", 1); shown.append(a)
        else:
            raw = raw.replace(a, r"{\,\cdots\,}", 1); shown.append("$" + a + "$")
    return raw, shown

def katex(pool):
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "i.json"), os.path.join(td, "o.json")
        json.dump(pool, open(i, "w"))
        subprocess.run(["node", os.path.join(HERE, "katex_batch.js"), i, o], check=True, cwd=HERE)
        return dict(zip(pool, json.load(open(o))))

def prepare(paper):  # 挖錨、收集數式、回傳 KaTeX 表與錯誤
    allq = paper["items"] + paper["calc"]; pool = set()
    for s in allq:
        s["挖"], s["示"] = dig(s)
        for t in [s["挖"]] + s["示"] + s["式"]: pool.update(maths(t))
    KX = katex(sorted(pool))
    return KX, [f"數式排不出來：{k}（{v[4:]}）" for k, v in KX.items() if v.startswith("ERR")]

def render(paper, out_dir, stem):
    KX, bad = prepare(paper); assert not bad, bad
    def R(t):
        parts = re.split(r"\$(.+?)\$", t)
        return "".join(KX[p] if i % 2 else E(p).replace("\x00", "<b>…</b>") for i, p in enumerate(parts))
    def qhtml(s):
        lines = "".join(f'<div class="l"><span class="k">{i}</span><span class="f">{R(x)}</span></div>' for i, x in enumerate(s["式"]))
        return (f'<div class="q"><div class="t"><b>{tag(s)}</b>　<b>題Quiz</b>｜{R(s["挖"])}</div>'
                f'<div class="c"><b>@題</b>("{E(s["讀"])}", [' + ", ".join(f'"{R(a)}"' for a in s["示"]) +
                f'], "{s["族"]} {FAM[s["族"]]}", "{E(s["母"])}")<br><b>def</b> 讀法(): <b>yield</b> {{"值": "□"}}</div>'
                f'<div class="d">{lines}</div></div>')
    B = []
    for zid, name, a, b in paper["zones"]:
        B.append(f'<div class="zh"># ─── 區 {zid}｜{name}｜for q in [Q{a:02d}–Q{b:02d}] ───</div>')
        B += [qhtml(s) for s in paper["items"] if a <= s["n"] <= b]
    B.append('<div class="zh"># ─── 計算｜分小題寫出推導與判定依據 ───</div>')
    B += [qhtml(c) for c in paper["calc"]]
    KCSS = "file://" + os.path.join(HERE, "node_modules/katex/dist/katex.min.css")
    title = paper.get("title", "微積分 P₂")
    css = '''@page{size:A4;margin:7mm 7mm 8mm}body{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:14pt;margin:0 0 .6mm;border-bottom:1pt solid #000;padding-bottom:.6mm}.sub{font-size:8pt;margin-bottom:1mm;line-height:1.35}
.cols{column-count:2;column-gap:6mm;column-rule:.5pt solid #000}
.zh{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:8.2pt;border-top:.8pt solid #000;padding:.4mm 0;margin-top:1.4mm;break-after:avoid}
.q{break-inside:avoid;padding:3.4mm 0 4.6mm;font-size:11pt;line-height:1.45}
.t{font-family:"Noto Serif","Noto Serif CJK TC",serif}.t>b{font-family:"Noto Sans Mono","Noto Sans CJK TC"}
.c{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:8.6pt;margin-top:.6mm}
.d{margin-top:1.4mm;font-size:10.6pt}.l{display:flex;align-items:baseline;margin:1.1mm 0}
.k{font-family:"Noto Sans Mono",monospace;font-weight:700;width:4mm;flex:none}.f{flex:1}
.katex{font-size:1.04em}.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
    H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{KCSS}"><style>{css}</style></head><body>'
         f'<h1>{E(title)}｜元語言考卷｜題Quiz｜非選 20＋計算 2</h1>'
         '<div class="sub">母版 P₁ 7・TT 7・TSn 6，計算取自 TSn 計一、計二；第 n 格的族 ＝ TT 第 n 題的族，鎖沿公式鏈移一站。'
         '題幹錨點挖成 …（數式內為 ⋯），依序填回 @題 方括號裡的原字。每題 0–4 行只掛通式：在計算紙上逐行代入本題、算差商與導數，寫到第 4 行的 ∴。卷面不寫字。</div>'
         f'<div class="cols">{"".join(B)}</div><div class="foot">{E(title)}｜元語言考卷</div></body></html>')
    os.makedirs(out_dir, exist_ok=True)
    out_dir = os.path.abspath(out_dir)
    hp, pp = os.path.join(out_dir, stem + ".html"), os.path.join(out_dir, stem + ".pdf")
    for z in (1, 0.9, 1.1, 0.82, 1.2, 0.75):   # 頁數要偶數：奇數頁就縮放重排
        open(hp, "w").write(H.replace("</style>", f".cols{{zoom:{z}}}</style>", 1))
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=4000",
                        "--no-pdf-header-footer", f"--print-to-pdf={pp}", "file://" + hp], capture_output=True)
        pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pp], capture_output=True, text=True).stdout).group(1))
        if pages % 2 == 0: break
    os.remove(hp)
    T = [f"{title}｜元語言考卷｜題Quiz｜非選 20＋計算 2"]
    for zid, name, a, b in paper["zones"] + [["計", "計算", None, None]]:
        T += ["", f"# ─── 區 {zid}｜{name} ───"]
        for s in ([x for x in paper["items"] if a <= x["n"] <= b] if a else paper["calc"]):
            T += [f'{tag(s)} 題Quiz｜' + s["挖"].replace("\x00", "…"),
                  f'@題("{s["讀"]}", [' + ", ".join(f'"{x}"' for x in s["示"]) + f'], "{s["族"]}", "{s["母"]}")',
                  'def 讀法(): yield {"值": "□"}'] + [f"  {i}  {x}" for i, x in enumerate(s["式"])]
    open(os.path.join(out_dir, stem + ".txt"), "w").write("\n".join(T) + "\n")
    return pages

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "p2_01.json")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "out")
    stem = sys.argv[3] if len(sys.argv) > 3 else "calc_P2_quiz"
    print("頁數", render(json.load(open(src)), out, stem))
