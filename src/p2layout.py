# P₂ 試題卷的共用版面（2026-12-03 起，三科四支排版程式共用）
# 每題四行，順序固定：
#   Qnn  @題("讀法前半", ["錨點"], …)        ← 讀法只寫到疑問詞前面
#        "去頭去尾的題幹 …"疑問詞？            ← 題幹只留含錨點的核心；… 只標錨點；疑問詞接在引號後
#        選項一 ｜ 選項二 ｜ 選項三 ｜ 選項四    ← 不加 A) B) 字母（微積分這一行換成 0–4 行通式）
#        最小場景：一行中文                    ← 補回去頭時刪掉、但解題要用的條件
# 不印 def 讀法()。字級：文字 6.9 pt、數式 7.5 pt。試題卷固定 2 頁。
import re, subprocess, os

TEXT_PT, MATH_PT, PAGES = 6.9, 7.5, 2
ASKW = ["多少", "多久", "多大", "多長", "多遠", "多快", "幾", "什麼", "哪", "如何", "怎麼", "怎樣", "為何", "為什麼",
        "誰", "是否", "會不會", "要不要", "有沒有", "能不能", "可不可以", "是正"]
BLANK = re.compile(r"_{3,}")

def split_ask(q):
    """讀法拆成（前半, 疑問詞以後）。找不到疑問詞時整句當前半，後半只留問號。"""
    q = q.strip(); hits = [q.find(w) for w in ASKW if w in q]
    if not hits: return q.rstrip("？?"), "？"
    i = min(hits); tail = q[i:]
    if not tail.endswith(("？", "?")): tail += "？"
    return q[:i].rstrip(), tail

def ask_rules(q):
    pre, _ = split_ask(q); e = []
    if not any(w in q for w in ASKW): e.append("讀法沒有疑問詞")
    elif not pre: e.append("讀法不要以疑問詞開頭：疑問詞放後面（例：「停止刺激後 G 蛋白的活化會持續多久？」）")
    return e

def _protect(t):
    keep = []
    def sub(m): keep.append(m.group(0)); return f"\x01{len(keep)-1}\x02"
    return re.sub(r"\$.+?\$", sub, t), keep

def _restore(t, keep): return re.sub(r"\x01(\d+)\x02", lambda m: keep[int(m.group(1))], t)

def core(stem, anchors, given=None):
    """題幹核心。有「核」就用核；舊資料沒有核時，只刪掉答案位置那一段和問句，前面的情境照留（不丟資訊）。"""
    if given: return given.strip()
    t, keep = _protect(stem.strip())
    sents = [s for s in re.split(r"(?<=[.;!?])\s+|(?<=[。；！？])", t) if s.strip()]
    out = []
    for s in sents:
        real = _restore(s, keep); has = [a for a in anchors if a in real]
        if BLANK.search(s):
            i = BLANK.search(s).start(); cut = max(s.rfind(", ", 0, i), s.rfind("，", 0, i))
            paren = " ".join(re.findall(r"\([^()]*\)|（[^（）]*）", s[i:]))
            if cut > 0 and all(_restore(s[:cut], keep).find(a) >= 0 for a in has):
                s = s[:cut].rstrip() + "."
            elif has:
                s = re.sub(r"\s*(?:is|are|was|were|為|是|等於|=|＝)?\s*_{3,}\s*", " ", s).strip()
                s = re.sub(r"\s+([.。，,])", r"\1", s)
            else:
                s = ""
            if paren and s: s = s.rstrip(".。") + " " + paren + "."
            elif paren and out: out[-1] = out[-1].rstrip(".。") + " " + paren + "."
        elif re.search(r"[?？]\s*$", s) and not has:
            s = ""
        if s.strip(): out.append(s.strip())
    j = ""
    for o in out: j += ("" if not j or j[-1] in "。；！？，" else " ") + o
    return _restore(j, keep)

def core_rules(x, anchors, stem_key="題"):
    """新資料必填：核（含每個錨點、無 ___、不是問句）、場景（中文一行、不洩漏錨點）。"""
    e = []; k = x.get("核"); sc = x.get("場景")
    if not k: e.append("缺 核（去頭去尾的題幹：只留含錨點的那段，不寫答案位置、不寫問句）")
    else:
        for a in anchors:
            if k.count(a) != 1: e.append(f"核 要剛好含一次錨點「{a}」")
        if BLANK.search(k): e.append("核 不寫答案位置 ___")
        if re.search(r"[?？]\s*$", k): e.append("核 不是問句（疑問詞由 @題 和題幹後面接上）")
    if not sc: e.append("缺 場景（最小場景：一行中文，補回去頭時刪掉、但解題要用的條件）")
    else:
        if not re.search(r"[一-鿿]", sc): e.append("場景 要用中文")
        if len(sc) > 60: e.append(f"場景 要一行以內（≤ 60 字，現在 {len(sc)} 字）")
        for a in anchors:
            if a in sc: e.append(f"場景 洩漏了錨點「{a}」")
    return e

def at_call(pre, anchors, *rest):
    """@題(...)：讀法前半是空的（舊資料以疑問詞開頭）就不印第一格。"""
    args = ([f'"{pre}"'] if pre else []) + ["[" + ", ".join(f'"{a}"' for a in anchors) + "]"] + [f'"{r}"' for r in rest]
    return "@題(" + ", ".join(args) + ")"

def opts_html(opts, esc):
    return '<div class="o">' + '<span class="sep"> ｜ </span>'.join(f"<span>{esc(o)}</span>" for o in opts) + "</div>"

def opts_txt(opts): return " ｜ ".join(opts)

def scene_html(sc, esc): return f'<div class="s">最小場景：{esc(sc)}</div>' if sc else ""

TODO = "（讀法待改寫）"

def zip_line(a, b, q):
    """zip 註解行：共同讀法只印這一次（甲案）。兩題的 @題 只留錨點，題幹後不再接疑問詞。"""
    pre, tail = split_ask(q)
    return f'# for A, B in zip([{a}], [{b}])：同機制、換一個變數｜共同讀法：{pre or TODO}"…"{tail}'

def item(tag, q, anchors, rest, stem_html, stem_txt, esc, opts=None, scene=None, body_html="", body_txt=(), zipped=False):
    """一題的四行（HTML, 純文字行）。opts＝選項；微積分改給 body_html／body_txt（0–4 行通式）。
    zipped：這題在一組 zip 裡，讀法已印在 zip 註解行，@題 不寫第一格、題幹後不接疑問詞。"""
    pre, tail = split_ask(q)
    if zipped: pre, tail = "", ""
    elif not pre: pre = TODO          # 舊資料以疑問詞開頭：標出來，不自己退讓
    at = at_call(pre, anchors, *rest)
    h = (f'<div class="q"><div class="c"><b>{esc(str(tag))}</b>　{esc(at)}</div><div class="t">"{stem_html}"{esc(tail)}</div>'
         + (opts_html(opts, esc) if opts else "") + body_html + scene_html(scene, esc) + "</div>")
    t = [f"{tag}  {at}", f'     "{stem_txt}"{tail}'] + (["     " + opts_txt(opts)] if opts else []) + list(body_txt) + (["     最小場景：" + scene] if scene else [])
    return h, t

CSS = f'''@page{{size:A4;margin:6mm 6mm 7mm}}body{{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000;font-size:{TEXT_PT}pt}}
h1{{font-family:"Noto Serif CJK TC";font-size:{TEXT_PT}pt;font-weight:700;margin:0 0 .5mm;border-bottom:.8pt solid #000;padding-bottom:.4mm}}
.sub{{font-size:{TEXT_PT}pt;margin-bottom:.8mm;line-height:1.3}}
.cols{{column-count:2;column-gap:4mm;column-rule:.4pt solid #000}}
.zh{{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:{TEXT_PT}pt;border-top:.7pt solid #000;padding:.3mm 0;margin-top:.9mm;break-after:avoid}}
.zp{{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-size:{TEXT_PT}pt;margin-top:.4mm;break-after:avoid}}.fig{{break-after:avoid}}
.q{{break-inside:avoid;padding:.9mm 0 1.2mm;font-size:{TEXT_PT}pt;line-height:1.3}}
.c{{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:{TEXT_PT}pt}}.c>b{{font-weight:700}}
.t{{font-family:"Noto Serif","Noto Serif CJK TC",serif;margin-left:2em}}
.o{{margin-left:2em}}.o .sep{{color:#000}}
.s{{margin-left:2em;font-family:"Noto Sans CJK TC"}}
.d{{margin-left:2em}}.l{{display:flex;align-items:baseline;margin:.3mm 0}}
.k{{font-family:"Noto Sans Mono",monospace;font-weight:700;width:3mm;flex:none}}.f{{flex:1}}
.katex{{font-size:{MATH_PT}pt}}
.foot{{position:fixed;bottom:0;right:0;font-size:{TEXT_PT}pt}}'''

SUB = ("每題四行：@題（讀法只寫到疑問詞前）、引號裡是去頭去尾的題幹（… 是錨點，依序填回 @題 方括號裡的原字；疑問詞接在引號後）、"
       "選項以「｜」分隔（依序對應答案本的 A–E）、最後一行最小場景。")

def print_pdf(H, out_dir, stem, extra=()):
    """印一次，不縮放（字級固定 6.9／7.5 pt）；回傳頁數。試題卷應剛好 2 頁，多了刪題、少了加題。"""
    out_dir = os.path.abspath(out_dir); os.makedirs(out_dir, exist_ok=True)
    hp, pp = os.path.join(out_dir, stem + ".html"), os.path.join(out_dir, stem + ".pdf")
    open(hp, "w").write(H)
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", *extra, "--no-pdf-header-footer",
                    f"--print-to-pdf={pp}", "file://" + hp], capture_output=True)
    os.remove(hp)
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pp], capture_output=True, text=True).stdout).group(1))

def page_note(n):
    return "" if n == PAGES else f"⚠ 試題卷要剛好 {PAGES} 頁，現在 {n} 頁：" + ("刪題" if n > PAGES else "加題") + "後重交"


def lineage_rules(paper, subj, root):
    """新卷要從前一張已驗證卷的差距量起：頂層 前卷＝packs/<科>/前卷差距.md 指定的卷；至少三分之一的題有 承（站名｜前卷題號）。"""
    import os, re as _re
    f = os.path.join(root, "packs", subj, "前卷差距.md")
    if not os.path.exists(f): return []
    m = _re.search(r"前卷：\*\*([^*]+)\*\*", open(f).read())
    if not m: return []
    want = m.group(1); e = []
    if paper.get("前卷") != want: e.append(f'頂層 前卷 要寫 "{want}"（從前一張已驗證卷的差距量起，見 packs/{subj}/前卷差距.md）')
    items = paper.get("items", []) + paper.get("calc", []) + paper.get("nonchoice", [])
    n = sum(1 for x in items if x.get("承"))
    if items and n * 3 < len(items): e.append(f'承 只有 {n} 題，至少要 {-(-len(items) // 3)} 題寫 "承": "站名｜前卷題號"')
    return e
