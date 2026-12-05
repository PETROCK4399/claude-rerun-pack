# P₂ 試題卷的共用版面：最小場景 → 引號題幹與讀法前半 → @題Quiz → 選項或通式。
# @題Quiz 的三格是疑問片語、挖掉的原字、七字以內的中文概念。
# 不印 def 讀法()。字級：文字 6.9 pt、數式 7.5 pt。試題卷固定 2 頁。
import json, re, subprocess, os

TEXT_PT, MATH_PT, PAGES = 6.9, 7.5, 2
ASKW = re.compile(
    r"多少|多久|多大|多長|多遠|多快|幾|什麼|哪|如何|怎麼|怎樣|為何|為什麼|何者|何時|何種|何處|"
    r"誰|是否|會不會|要不要|有沒有|能不能|可不可以|是正|\b(?:who|whom|whose|what|which|when|where|why|how)\b",
    re.IGNORECASE,
)
HAN = re.compile(r"[一-鿿]")
IDEA_CONCEPT = re.compile(r"[㐀-䶿一-鿿豈-﫿]{1,7}")
BLANK = re.compile(r"_{3,}")

def split_ask(q):
    """把讀法拆成題幹後的前半與 @題Quiz 第一格。"""
    q = q.strip().rstrip("？?")
    match = ASKW.search(q)
    i = match.start() if match else 0
    return q[:i].rstrip(), q[i:]

def ask_rules(q):
    if ASKW.search(q) or re.search(r"嗎[？?]?\s*$", q):
        return []
    return ["讀法沒有疑問詞"]

def idea_rules(idea):
    if not isinstance(idea, str) or not IDEA_CONCEPT.fullmatch(idea.strip()):
        return ["IDEA 要寫成 1–7 個中文字的相關概念"]
    return []

def idea_concept(idea, topic):
    """舊卷取區名、題族或區名中完整的短概念。"""
    topic = topic or ""
    for concept in (idea, topic, *re.split(r"[、，｜／與和及的\s]+", topic)):
        if not idea_rules(concept):
            return concept.strip()
    return "題幹條件"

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
        if re.search(r"[?？]\s*$", k): e.append("核 只留題幹核心，疑問詞放 @題Quiz 第一格")
    if not sc: e.append("缺 場景（最小場景：一行中文，補回去頭時刪掉、但解題要用的條件）")
    else:
        if not HAN.search(sc): e.append("場景 要用中文")
        if len(sc) > 60: e.append(f"場景 要一行以內（≤ 60 字，現在 {len(sc)} 字）")
        for a in anchors:
            if a in sc: e.append(f"場景 洩漏了錨點「{a}」")
    if "IDEA" in x: e += idea_rules(x["IDEA"])
    return e

def at_call(ask, anchors, idea, quote, quote_anchor=None):
    quote_anchor = quote_anchor or quote
    anchor_list = ", ".join(quote_anchor(a) for a in anchors)
    return f"@題Quiz({quote(ask)}, [{anchor_list}], {quote(idea)})"

def opts_html(opts, esc):
    return '<div class="o">' + '<span class="sep"> ｜ </span>'.join(f"<span>{esc(o)}</span>" for o in opts) + "</div>"

def opts_txt(opts): return " ｜ ".join(opts)

def zip_line(a, b):
    return f"# for A, B in zip([{a}], [{b}])：同機制、換一個變數"

def item(tag, q, anchors, stem_html, stem_txt, esc, *,
         opts=None, scene=None, idea=None, topic=None, body_html="", body_txt=(), anchor_html=None):
    """把一題排成 HTML 和純文字。微積分在末尾排通式。"""
    pre, ask = split_ask(q)
    scene = "最小場景：" + (scene or "見題幹。")
    idea = idea_concept(idea, topic)

    def quote(s):
        return json.dumps(s, ensure_ascii=False)

    html_anchor = (lambda a: f'"{anchor_html(a)}"') if anchor_html else None
    html_call = at_call(ask, anchors, idea, lambda s: esc(quote(s)), html_anchor)
    h = (f'<div class="q"><div class="s"><b>{esc(str(tag))}</b>　{esc(scene)}</div>'
         f'<div class="t">"{stem_html}"{esc(pre)}</div><div class="c">{html_call}</div>'
         + (opts_html(opts, esc) if opts else "") + body_html + "</div>")
    t = [f"{tag}  {scene}", f'     "{stem_txt}"{pre}', f"     {at_call(ask, anchors, idea, quote)}"]
    if opts: t.append("     " + opts_txt(opts))
    return h, t + list(body_txt)

CSS = f'''@page{{size:A4;margin:6mm 6mm 7mm}}body{{margin:0;font-family:"Noto Sans","Noto Sans CJK TC";color:#000;font-size:{TEXT_PT}pt}}
h1{{font-family:"Noto Serif CJK TC";font-size:{TEXT_PT}pt;font-weight:700;margin:0 0 .5mm;border-bottom:.8pt solid #000;padding-bottom:.4mm}}
.sub{{font-size:{TEXT_PT}pt;margin-bottom:.8mm;line-height:1.3}}
.cols{{column-count:2;column-gap:4mm;column-rule:.4pt solid #000}}
.zh{{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-weight:700;font-size:{TEXT_PT}pt;border-top:.7pt solid #000;padding:.3mm 0;margin-top:.9mm;break-after:avoid}}
.zp{{font-family:"Noto Sans Mono","Noto Sans CJK TC";font-size:{TEXT_PT}pt;margin-top:.4mm;break-after:avoid}}.fig{{break-after:avoid}}
.q{{break-inside:avoid;padding:.75mm 0 1mm;font-size:{TEXT_PT}pt;line-height:1.27}}
.c{{font-family:"Noto Sans Mono","Noto Sans CJK TC",monospace;font-size:{TEXT_PT}pt;margin-left:1em;overflow-wrap:anywhere}}
.t{{font-family:"Noto Serif","Noto Serif CJK TC",serif;margin-left:2em}}
.o{{margin-left:2em}}.o .sep{{color:#000}}
.s{{font-family:"Noto Sans CJK TC"}}
.d{{margin-left:2em}}.l{{display:flex;align-items:baseline;margin:.3mm 0}}
.k{{font-family:"Noto Sans Mono",monospace;font-weight:700;width:3mm;flex:none}}.f{{flex:1}}
.katex{{font-size:{MATH_PT}pt}}
.foot{{position:fixed;bottom:0;right:0;font-size:{TEXT_PT}pt}}'''

ORDER = "每題依序讀最小場景、引號題幹、@題Quiz（疑問片語、錨點、七字以內的中文概念）。"
SUB = ORDER + "選項排在最後，以「｜」分隔，依序對應答案本的 A–E。"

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
