# 微積分 P₂｜元語言考卷（題Quiz，全非選）：讀一張卷的 JSON，印成 A4 直式雙欄 2 頁 PDF（文字 6.9 pt、數式 7.5 pt）；每題掛 0–4 行通式；無色塊、無淡灰線
# 用法：python3 p2calc.py 卷.json 輸出資料夾 [檔名]
import html, re, json, subprocess, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import p2layout as PL
E = html.escape
FAM = {"F1": "差商定義", "F2": "鏈鎖前提", "F3": "變底變指", "F4": "隱微分", "F5": "均值定理", "F6": "法則邊界",
       "F7": "∞−∞", "F8": "1^∞", "F9": "臨界數", "F10": "極值", "F11": "單調", "F12": "凹性", "F13": "漸近線", "F14": "法則改寫"}

def tag_(s): return s["n"] if isinstance(s["n"], str) else f'{s["n"]:02d}'
def maths(t): return re.findall(r"\$(.+?)\$", t)

def dig(s):  # 錨點挖成 …：$…$ 整段或含中文的字換成 …；數式內片段換成 ⋯（只挖去頭去尾後的題幹核心）
    raw = PL.core(s["題"], s["錨"], s.get("核")); shown = []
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
    allq = paper["items"] + paper.get("calc", []); pool = set()
    for s in allq:
        s["挖"], s["示"] = dig(s)
        for t in [s["挖"]] + s["示"] + s["式"]: pool.update(maths(t))
    KX = katex(sorted(pool))
    return KX, [f"數式排不出來：{k}（{v[4:]}）" for k, v in KX.items() if v.startswith("ERR")]

def zones_of(paper):  # 兩種卷都轉成 [{id, 名, qs(印出順序), zip[(a,b)], 圖}]
    if paper.get("全卷") or (paper["zones"] and isinstance(paper["zones"][0], dict)):
        return [dict(id=z["id"], 名=z["名"], qs=z["qs"], zip=[tuple(x[:2]) for x in z.get("zip", [])], 圖=z.get("圖")) for z in paper["zones"]]
    return [dict(id=a, 名=b, qs=[s["n"] for s in paper["items"] if lo <= s["n"] <= hi], zip=[], 圖=None) for a, b, lo, hi in paper["zones"]]

def order(z):  # zip 兩題先印、緊接在一起，其餘照 qs
    out = [];
    for a, b in z["zip"]: out += [a, b]
    return out + [q for q in z["qs"] if q not in out]

def qn(n): return f"Q{n:02d}" if isinstance(n, int) else str(n)

def figsvg(g):  # 判讀圖：縱軸原字、橫軸標點，可給曲線 f(x)；黑線、無底色
    import math
    W, H, L, B = 300, 120, 30, 20
    lo, hi = g.get("xr", [0, 1]); xs = g.get("x", [])
    X = lambda x: L + (x - lo) / (hi - lo) * (W - L - 8)
    parts = [f'<line x1="{L}" y1="{H-B}" x2="{W-4}" y2="{H-B}"/><line x1="{L}" y1="6" x2="{L}" y2="{H-B}"/>',
             f'<text x="{L+4}" y="12" font-size="9">{E(g.get("y", ""))}</text>']
    if g.get("f"):
        env = {k: getattr(math, k) for k in ("sin", "cos", "tan", "exp", "log", "sqrt", "atan", "pi", "e")}; env.update(abs=abs, min=min, max=max)
        pts = []
        for i in range(161):
            x = lo + (hi - lo) * i / 160
            try: y = eval(g["f"], {"__builtins__": {}}, dict(env, x=x)); pts.append((x, float(y)))
            except Exception: pts.append((x, None))
        ys = [y for _, y in pts if y is not None and abs(y) < 1e6] or [0, 1]
        y0, y1 = g.get("yr", [min(ys), max(ys)]); y1 = y1 if y1 > y0 else y0 + 1
        Y = lambda y: (H - B) - (y - y0) / (y1 - y0) * (H - B - 16)
        seg, d = [], ""
        for x, y in pts:
            if y is None or not y0 - (y1 - y0) <= y <= y1 + (y1 - y0): seg.append(d); d = ""; continue
            d += ("L" if d else "M") + f"{X(x):.1f},{Y(y):.1f}"
        seg.append(d)
        parts += [f'<path d="{d}" fill="none" stroke-width="1.3"/>' for d in seg if d]
    for i, lab in enumerate(xs):
        x = X(g["xv"][i]) if g.get("xv") else L + (i + 1) * (W - L - 8) / (len(xs) + 1)
        parts.append(f'<line x1="{x:.1f}" y1="{H-B-3}" x2="{x:.1f}" y2="{H-B+3}"/><text x="{x:.1f}" y="{H-B+13}" font-size="9" text-anchor="middle">{E(lab)}</text>')
    return f'<svg width="{W}" height="{H}" stroke="#000" fill="#000" stroke-width=".8" style="display:block;margin:1mm 0">{"".join(parts)}</svg>'

def render(paper, out_dir, stem):
    KX, bad = prepare(paper); assert not bad, bad
    def R(t):
        parts = re.split(r"\$(.+?)\$", t)
        return "".join(KX[p] if i % 2 else E(p).replace("\x00", "<b>…</b>") for i, p in enumerate(parts))
    zset = {n for z in zones_of(paper) for pr in z["zip"] for n in pr}
    def qitem(s):
        lines = "".join(f'<div class="l"><span class="k">{i}</span><span class="f">{R(x)}</span></div>' for i, x in enumerate(s["式"]))
        tag = qn(s["n"]) if (paper.get("全卷") or isinstance(paper["zones"][0], dict)) else tag_(s)
        return PL.item(tag, s["讀"], s["示"], (f'{s["族"]} {FAM[s["族"]]}', s["母"]), R(s["挖"]), s["挖"].replace("\x00", "…"), E,
                       scene=s.get("場景"), zipped=s["n"] in zset, body_html=f'<div class="d">{lines}</div>', body_txt=[f"     {i}  {x}" for i, x in enumerate(s["式"])])
    def qhtml(s):
        h = qitem(s)[0]   # @題 方括號裡的錨點要經 KaTeX 排
        for a in s["示"]: h = h.replace(E(f'"{a}"'), f'"{R(a)}"', 1)
        return h
    B = []; byn = {s["n"]: s for s in paper["items"] + paper.get("calc", [])}; full = paper.get("全卷")
    mo = {"P1": "P₁", "TT": "TT", "TSn": "TSn"}.get(full, "")
    for z in zones_of(paper):
        seq = order(z)
        B.append(f'<div class="zh"># ─── 區 {z["id"]}｜{E(z["名"])}｜for q in [{", ".join(qn(n) for n in seq)}] ───</div>')
        if z["圖"]: B.append(f'<div class="fig">{figsvg(z["圖"])}</div>')
        zp = {a: b for a, b in z["zip"]}
        for n in seq:
            if n in zp: B.append(f'<div class="zp">{E(PL.zip_line((mo + " " if mo else "") + qn(n), (mo + " " if mo else "") + qn(zp[n]), byn[n]["讀"]))}</div>')
            B.append(qhtml(byn[n]))
    if paper.get("calc") and not full:
        B.append('<div class="zh"># ─── 計算｜分小題寫出推導與判定依據 ───</div>')
        B += [qhtml(c) for c in paper["calc"]]
    KCSS = "file://" + os.path.join(HERE, "node_modules/katex/dist/katex.min.css")
    title = paper.get("title", "微積分 P₂")
    nq = len(paper["items"]) + (len(paper.get("calc", [])) if full else 0)
    zipmode = isinstance(paper["zones"][0], dict)
    head = f"非選 {nq} 題" if full else (f"非選 {len(paper['items'])} 題" if zipmode else "非選 20＋計算 2")
    sub = (f"母版 {mo} 全卷：每題各出一題，區照母版；zip 兩題同機制、換一個變數；有圖的區從圖出。" if full else
           paper.get("sub", "") if zipmode else
           "母版 P₁ 7・TT 7・TSn 6，計算取自 TSn 計一、計二；第 n 格的族 ＝ TT 第 n 題的族，鎖沿公式鏈移一站。")
    css = PL.CSS
    H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{KCSS}"><style>{css}</style></head><body>'
         f'<h1>{E(title)}｜元語言考卷｜題Quiz｜{head}</h1>'
         f'<div class="sub">{sub}'
         '每題四行：@題（讀法只寫到疑問詞前）、引號裡是去頭去尾的題幹（… 是錨點，數式內為 ⋯，依序填回 @題 方括號裡的原字；疑問詞接在引號後）、0–4 行通式、最後一行最小場景。在計算紙上逐行代入本題、寫到第 4 行的 ∴；卷面不寫字。</div>'
         f'<div class="cols">{"".join(B)}</div><div class="foot">{E(title)}｜元語言考卷</div></body></html>')
    os.makedirs(out_dir, exist_ok=True)
    out_dir = os.path.abspath(out_dir)
    pages = PL.print_pdf(H, out_dir, stem, ("--allow-file-access-from-files", "--virtual-time-budget=4000"))
    T = [f"{title}｜元語言考卷｜題Quiz｜{head}"]
    ZS = [(z, order(z)) for z in zones_of(paper)] + ([] if full or not paper.get("calc") else [(dict(id="計", 名="計算", zip=[], 圖=None), [c["n"] for c in paper["calc"]])])
    for z, seq in ZS:
        T += ["", f'# ─── 區 {z["id"]}｜{z["名"]}｜for q in [{", ".join(qn(n) for n in seq)}] ───']
        if z["圖"]: T.append(f'# 圖：縱軸 {z["圖"].get("y", "")}｜橫軸 ' + "、".join(z["圖"].get("x", [])))
        zp = {a: b for a, b in z["zip"]}
        for s in (byn[n] for n in seq):
            if s["n"] in zp: T.append(PL.zip_line((mo + " " if mo else "") + qn(s["n"]), (mo + " " if mo else "") + qn(zp[s["n"]]), s["讀"]))
            T += qitem(s)[1]
    open(os.path.join(out_dir, stem + ".txt"), "w").write("\n".join(T) + "\n")
    return pages

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "p2_01.json")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "out")
    stem = sys.argv[3] if len(sys.argv) > 3 else "calc_P2_quiz"
    print("頁數", render(json.load(open(src)), out, stem))
