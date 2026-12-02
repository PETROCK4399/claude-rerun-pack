# 選擇題科目（bio、chem6）的 P₂：ChatGPT 交 data/<科>/p2_NN.json，這裡驗收並排版。
# 區、zip、圖是排版程式畫出來的，不靠 AI 自己打字，所以「有沒有」可以保證。
import html, json, os, re, subprocess, sys
E = html.escape; L = "ABCDE"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASK = re.compile(r"[？?]|幾|多少|什麼|哪|如何|怎麼|誰|是否")

def cfg(subj):
    return json.load(open(os.path.join(ROOT, "subjects", subj, "config.json")))

# ── 驗收 ──
def check(subj, p):
    C = cfg(subj); err = []
    items = p.get("items", []); byn = {x.get("n"): x for x in items}
    if len(byn) != len(items): err.append("題號重複")
    zs = p.get("zones", [])
    if not zs: err.append("沒有 zones（每張 P₂ 都要分區）")
    seen = [q for z in zs for q in z.get("qs", [])]
    if sorted(seen) != sorted(byn): err.append("zones 的 qs 要剛好涵蓋每一題各一次")
    figz = []
    for z in zs:
        zid = z.get("id", "?"); qs = z.get("qs", []); zp = [tuple(x[:2]) for x in z.get("zip", [])]
        if not z.get("名"): err.append(f"區 {zid}：缺區名")
        if len(qs) >= 2 and not zp: err.append(f"區 {zid}：兩題以上的區至少一組 zip")
        used = [n for pr in zp for n in pr]
        if len(used) != len(set(used)): err.append(f"區 {zid}：一題只能進一組 zip")
        for a, b in zp:
            if a not in qs or b not in qs: err.append(f"區 {zid}：zip {a}／{b} 要在本區內"); continue
            A, B = byn[a], byn[b]
            if A.get("讀") != B.get("讀"): err.append(f"zip {a}／{b}：讀法要相同（同機制）")
            if A.get("錨") == B.get("錨"): err.append(f"zip {a}／{b}：錨點要不同（換一個變數）")
        g = z.get("圖")
        if g:
            if not g.get("y") or not g.get("x"): err.append(f"區 {zid}：圖要有 y（縱軸原字）與 x（橫軸標點）")
            for s in g.get("series", []):
                if len(s.get("v", [])) != len(g.get("x", [])): err.append(f"區 {zid}：圖的 {s.get('name')} 點數要等於橫軸標點數")
            if not any(re.search(r"In the figure|如圖", byn.get(q, {}).get("題", "")) for q in qs):
                err.append(f"區 {zid}：有圖的區至少一題寫 In the figure／如圖")
            figz.append(zid)
    if not figz: err.append("整張卷至少一區有圖")
    full = p.get("全卷"); F = C.get("full", {}).get(full, {}) if full else {}
    for zid in F.get("figzones", []):
        if zid not in figz: err.append(f"全卷：母版區 {zid} 有圖規格，這區要畫圖")
    trace = F.get("trace") if full else None
    for x in items:
        n = x.get("n"); e = []; face = x.get("面", "選擇")
        if face in ("非選", "申論"):
            for f in ("母", "讀", "錨", "題", "核", "要點"):
                if f not in x: e.append(f"缺 {f}")
            if "選" in x: e.append(f"{face}題不放 選")
            if not ASK.search(x.get("讀", "")): e.append("讀法不是問句")
            for a in x.get("錨", []):
                if a not in x.get("題", ""): e.append(f"錨點「{a}」不在題幹裡")
            k = x.get("要點", [])
            if not 2 <= len(k) <= 4: e.append("要點要 2–4 條")
            if any(not re.match(r"^(序列|增長|樞紐|對立)｜", t) for t in k): e.append("每條要點以 序列｜／增長｜／樞紐｜／對立｜ 開頭")
            if face == "申論" and not any(t.startswith("增長｜") for t in k): e.append("申論題至少一條 增長｜（換一個條件推到結論）")
            if face == "非選" and not any(t.startswith("樞紐｜") for t in k): e.append("非選題至少一條 樞紐｜（推到 ∴ 的那幾步）")
            if e: err.append(f"Q{n}：" + "；".join(e))
            continue
        if face != "選擇": err.append(f"Q{n}：面 只能是 選擇／非選／申論"); continue
        for f in ("母", "讀", "錨", "題", "選", "答"):
            if f not in x: e.append(f"缺 {f}")
        if e: err.append(f"Q{n}：" + "；".join(e)); continue
        if not ASK.search(x["讀"]): e.append("讀法不是問句")
        if not 1 <= len(x["錨"]) <= 2: e.append(f"錨點 {len(x['錨'])} 個（要 1–2 個）")
        for a in x["錨"]:
            if a not in x["題"]: e.append(f"錨點「{a}」不在題幹裡")
        if len(re.findall(r"_{3,}", x["題"])) != 1: e.append("答案位置 ___ 要剛好一個")
        if not 4 <= len(x["選"]) <= 5: e.append("選項要 4–5 個")
        if len(set(x["選"])) != len(x["選"]): e.append("選項重複")
        if x["答"] not in L[:len(x["選"])]: e.append(f"答 {x['答']} 不在選項裡")
        if trace and isinstance(n, int) and n <= len(trace) and x["答"] != trace[n - 1]: e.append(f"答 {x['答']} ≠ 作答串第 {n} 個 {trace[n-1]}")
        if e: err.append(f"Q{n}：" + "；".join(e))
    return err

# ── 判讀圖：類別橫軸＋折線（第二條起虛線），或給 f(x) 畫曲線 ──
def figsvg(g):
    W, H, Lm, B = 300, 128, 34, 22; xs = g["x"]; S = g.get("series", [])
    vals = [v for s in S for v in s["v"]] or [0, 1]; y0 = min(0, min(vals)); y1 = max(vals) or 1
    X = lambda i: Lm + (i + 0.5) * (W - Lm - 10) / len(xs)
    Y = lambda v: (H - B) - (v - y0) / (y1 - y0) * (H - B - 18)
    out = [f'<line x1="{Lm}" y1="{H-B}" x2="{W-6}" y2="{H-B}"/><line x1="{Lm}" y1="8" x2="{Lm}" y2="{H-B}"/>',
           f'<text x="{Lm+4}" y="13" font-size="9" stroke="none">{E(g["y"])}</text>']
    ticks = sorted(set(round(v, 6) for v in vals))
    for v in ticks[:6]: out.append(f'<text x="{Lm-4}" y="{Y(v)+3:.1f}" font-size="8" text-anchor="end" stroke="none">{v:g}</text>')
    for i, lab in enumerate(xs): out.append(f'<text x="{X(i):.1f}" y="{H-B+13}" font-size="9" text-anchor="middle" stroke="none">{E(lab)}</text>')
    for k, s in enumerate(S):
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(s["v"]))
        out.append(f'<path d="{d}" fill="none" stroke-width="1.2"{" stroke-dasharray=\"4 3\"" if k else ""}/>')
        out += [f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="2" stroke="none"/>' for i, v in enumerate(s["v"])]
        out.append(f'<text x="{W-8}" y="{14 + 11*k}" font-size="8.5" text-anchor="end" stroke="none">{"– –" if k else "——"} {E(s.get("name",""))}</text>')
    if g.get("note"): out.append(f'<text x="{(Lm+W)/2:.0f}" y="{H-B-6}" font-size="8.5" text-anchor="middle" stroke="none">{E(g["note"])}</text>')
    return f'<svg width="{W}" height="{H}" stroke="#000" fill="#000" stroke-width=".8" style="display:block;margin:1mm 0">{"".join(out)}</svg>'

def order(z):
    seq = [n for pr in z.get("zip", []) for n in pr[:2]]
    return seq + [q for q in z["qs"] if q not in seq]

def dig(x):
    raw = x["題"]; an = sorted(x["錨"], key=raw.index)
    for a in an: raw = raw.replace(a, "\x00", 1)
    return E(raw).replace("\x00", "<b>…</b>"), an

def render(subj, p, out_dir, stem):
    out_dir = os.path.abspath(out_dir); os.makedirs(out_dir, exist_ok=True)
    byn = {x["n"]: x for x in p["items"]}; B = []; T = [p["title"], ""]; key = []
    for z in p["zones"]:
        seq = order(z); lst = ", ".join(f"Q{n:02d}" for n in seq)
        B.append(f'<div class="zh"># ─── 區 {E(str(z["id"]))}｜{E(z["名"])}｜for q in [{lst}] ───</div>'); T.append(f'# ─── 區 {z["id"]}｜{z["名"]}｜for q in [{lst}] ───')
        if z.get("圖"): B.append(f'<div class="fig">{figsvg(z["圖"])}</div>'); T.append(f'# 圖：縱軸 {z["圖"]["y"]}｜橫軸 ' + "、".join(z["圖"]["x"]))
        zp = {a: b for a, b in (pr[:2] for pr in z.get("zip", []))}
        for n in seq:
            x = byn[n]; st, an = dig(x)
            if n in zp:
                zl = f"# for A, B in zip([Q{n:02d}], [Q{zp[n]:02d}])：同機制、換一個變數"; B.append(f'<div class="zp">{E(zl)}</div>'); T.append(zl)
            at = f'@題("{x["讀"]}", [' + ", ".join(f'"{a}"' for a in an) + f'], "{x["母"]}")'
            if x.get("面", "選擇") != "選擇":
                B.append(f'<div class="q"><div class="t"><b>Q{n:02d}</b>　<b>{x["面"]}</b>｜{st}</div><div class="c">{E(at)}</div></div>')
                T += [f'Q{n:02d} {x["面"]}｜' + html.unescape(re.sub("<[^>]+>", "", st)), at]
                key.append((n, x["面"], "；".join(x["要點"]), x["母"] + "｜核 " + x["核"])); continue
            B.append(f'<div class="q"><div class="t"><b>Q{n:02d}</b>　<b>題Quiz</b>｜{st}</div><div class="c">{E(at)}<br><b>def</b> 讀法(): <b>yield</b> {{"值": "□"}}</div>'
                     '<div class="o">' + "".join(f"<span>{L[i]}) {E(o)}</span>" for i, o in enumerate(x["選"])) + "</div></div>")
            T += [f"Q{n:02d} 題Quiz｜" + html.unescape(re.sub("<[^>]+>", "", st)), at, "  ".join(f"{L[i]}) {o}" for i, o in enumerate(x["選"]))]
            key.append((n, x["答"], x["選"][L.index(x["答"])], x["母"]))
    for c in p.get("nonchoice", []):
        if not B[-1].startswith('<div class="zh"># ─── 非選'): B.append('<div class="zh"># ─── 非選｜寫出算式、終值、單位、正負號 ───</div>')
        B.append(f'<div class="q"><div class="t"><b>{E(str(c["n"]))}</b>　<b>題Quiz</b>｜{E(c["題"])}</div></div>'); T.append(f'{c["n"]} 題Quiz｜{c["題"]}')
    css = '''@page{size:A4;margin:7mm 7mm 8mm}body{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000}
h1{font-family:"Noto Serif CJK TC";font-size:12.5pt;margin:0 0 .6mm;border-bottom:1pt solid #000;padding-bottom:.6mm}.sub{font-size:7pt;margin-bottom:1mm}
.cols{column-count:2;column-gap:5mm;column-rule:.4pt solid #000}
.zh{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:7.3pt;border-top:.8pt solid #000;padding:.4mm 0;margin-top:1.2mm;break-after:avoid}
.zp{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-size:7pt;margin-top:.6mm;break-after:avoid}.fig{break-after:avoid}
.q{break-inside:avoid;padding:1.6mm 0 2.2mm;font-size:8.6pt;line-height:1.3}
.t{font-family:"Noto Serif","Noto Serif CJK TC",serif}.t b{font-family:"Noto Sans Mono","Noto Sans CJK TC"}
.c{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:7.6pt}
.o{font-size:8.4pt;margin-left:2mm}.o span{margin-right:2.6mm;display:inline-block}
.foot{position:fixed;bottom:0;right:0;font-size:6.5pt}'''
    sub = p.get("sub", "") + "題幹錨點挖成 …，依序填回 @題 方括號裡的原字；答案位置是 _____；作答只寫在計算紙。"
    H = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body><h1>{E(p["title"])}｜元語言考卷｜題Quiz</h1>'
         f'<div class="sub">{E(sub)}</div><div class="cols">{"".join(B)}</div><div class="foot">{E(p["title"])}｜元語言考卷</div></body></html>')
    hp, pp = os.path.join(out_dir, stem + ".html"), os.path.join(out_dir, stem + ".pdf")
    for zm in (1, 0.92, 1.08, 0.85, 1.16, 0.78):
        open(hp, "w").write(H.replace("</style>", f".cols{{zoom:{zm}}}</style>", 1))
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pp}", "file://" + hp], capture_output=True)
        pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pp], capture_output=True, text=True).stdout).group(1))
        if pages % 2 == 0: break
    os.remove(hp)
    ans = "".join(k[1] if len(k[1]) == 1 else "·" for k in sorted(key))
    open(os.path.join(out_dir, stem + ".txt"), "w").write("\n".join(T) + "\n")
    open(os.path.join(out_dir, stem + "_key.txt"), "w").write("答案串 " + " ".join(ans[i:i+5] for i in range(0, len(ans), 5)) + "\n\n" +
        "\n".join(f"Q{n:02d} {a}　{v}　{m}" for n, a, v, m in sorted(key)) + "\n" + "".join(f'{c["n"]}　{c.get("答","")}\n' for c in p.get("nonchoice", [])))
    return pages

# ── 主程式：python3 p2mc.py <data_dir> <repo_root> [--render] ──
if __name__ == "__main__":
    import hashlib
    D, R = sys.argv[1], os.path.abspath(sys.argv[2]); do = "--render" in sys.argv
    rep = ["# 資料驗收｜選擇題科目 P₂（data/<bio|chem6>/p2_NN.json）", "", "每張都要有區、zip、圖；區頭、zip 註解行、圖由 Claude 的排版程式畫出。", ""]; todo = 0; bad = 0
    for subj in ("bio", "chem6"):
        d = os.path.join(D, subj)
        fs = sorted(f for f in os.listdir(d) if re.fullmatch(r"p2_\d{2}\.json", f)) if os.path.isdir(d) else []
        for f in fs:
            raw = open(os.path.join(d, f), "rb").read()
            try: p = json.loads(raw); err = check(subj, p)
            except Exception as ex: err = [f"JSON 讀不進來：{ex}"]
            stem = f"{subj}_P2_{f[3:5]}"; od = os.path.join(R, "subjects", subj, "p2"); sha = hashlib.sha1(raw).hexdigest()
            shaf = os.path.join(od, stem + ".sha")
            if err:
                bad += 1; rep += [f"## ✗ {subj}/{f}", *[f"- {e}" for e in err], ""]; continue
            done = os.path.exists(shaf) and open(shaf).read().strip() == sha
            if not done: todo += 1
            if do and not done:
                pg = render(subj, p, od, stem); open(shaf, "w").write(sha); rep += [f"## ✓ {subj}/{f}｜排版 {pg} 頁", ""]
            else: rep += [f"## ✓ {subj}/{f}" + ("" if done else "｜待排版"), ""]
    if len(rep) == 4: rep.append("（還沒有 P₂ 資料）")
    os.makedirs(os.path.join(R, "reports"), exist_ok=True); open(os.path.join(R, "reports", "data_p2mc.md"), "w").write("\n".join(rep) + "\n")
    print("\n".join(rep)); print(f"TODO={todo}")
    sys.exit(1 if bad else 0)
