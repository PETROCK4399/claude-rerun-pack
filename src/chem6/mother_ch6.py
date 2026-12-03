# 普化 Ch6｜母版 × 出題碼（區記錄版）：左欄人類母版（種子題），右欄 AI 出題碼（五個欄位）
import html, re, json, subprocess, importlib, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.environ.get("OUT", os.path.join(HERE, "out"))
E = html.escape
_ns = {}; exec(open(os.path.join(HERE, "pr5d_lib.py")).read(), _ns)
code_hl, CSS, page = _ns["code_hl"], _ns["CSS"], _ns["page"]
TRACE = "CEBDACCDDD" "AABDDBACBC" "CBACAC"

ZN = {  # 區名（左欄）與圖規格（y, [x 刻度]）
 "P1": {"I": ("狀態函數與符號", None), "II": ("定容、赫斯與生成式", None),
        "III": ("功、內能與比熱", ("P_ext (atm)", ["V₁", "V₂"])), "IV": ("反應熱計量", ("ΔH°f (kJ/mol)", ["elements", "reactants", "products"])),
        "V": ("赫斯、量熱與 Δn", None), "VI": ("質量換算與混合", ("temperature (°C)", ["cold", "final", "hot"]))},
 "TTa": {"6A": ("內能與狀態函數", None), "6B": ("壓力體積功與焓", ("P_ext (atm)", ["V₁", "V₂"])),
         "6C": ("熱容量與量熱", ("temperature (°C)", ["cold", "final", "hot"])), "6D": ("反應熱與化學計量", None),
         "6E": ("赫斯定律", None), "6F": ("標準生成焓", ("ΔH°f (kJ/mol)", ["elements", "reactants", "products"])), "6G": ("燃料與能源", None)},
 "TSn": {"I": ("第一定律與功", ("P_ext (atm)", ["V₁", "V₂"])), "II": ("真空、Δn 與熱交換", None),
         "III": ("量熱計", ("temperature (K)", ["cold", "final", "hot"])), "IV": ("金屬、ξ 與外界", None),
         "V": ("限量與比值", None), "VI": ("赫斯", None), "VII": ("簡答：赫斯、生成焓與能源", ("ΔH°f (kJ/mol)", ["elements", "reactants", "products"]))},
}
CMAP = {"P1": {"I": "6A", "II": "6F", "III": "6B", "IV": "6D", "V": "6E", "VI": "6C"},
        "TTa": {k: k for k in ["6A", "6B", "6C", "6D", "6E", "6F", "6G"]},
        "TSn": {"I": "6B", "II": "6C", "III": "6C", "IV": "6D", "V": "6D", "VI": "6E", "VII": "6G"}}
DRAW = {"P1": [1, 4, 7, 10, 13, 16, 19, 22, 25, "II-1", "II-2"],
        "TTa": [(2, 2), (5, 9), (8, 30), (11, 34), (14, 44), (17, 47), (20, 53), (23, 95), (26, 63)],
        "TSn": [3, 6, 9, 12, 15, 18, 21, 24]}

DECOR = '''def ifAndOnlyIf(區, 契約, 上限=3):            # 出題修飾器：一區 ≙ 一條公式鏈
    鏈, 運算子 = 契約.鏈, 契約.突變
    def 裝飾(區函式):
        def wrapper():
            # ① problem storing（區頭｜Open-A）：區、zip、圖，都是存題的地方
            if 區.鏈 is None: 鏈 = yield 區.寫出公式鏈()       # if 區
            elif 區.zip: 對 = yield 區.zip                    # elif zip
            andOnlyIf 區.圖: 圖 = yield 區.畫圖()               # andOnlyIf 圖
            for 母版 in 區函式():                             # for q in [...]：左欄人類母版
                for 次 in range(上限):
                    答 = yield 母版.作答(鏈)                  # ② 序列：答母版，字母照串[n]
                    新鎖 = 答.鎖.移一站(鏈)                   # ③ 增長：鎖移一站＝▶ 呼叫點
                    式 = 鏈.往下游推(新鎖)                    # ④ 樞紐：新題的可計算式
                    誘答 = [op(式, 鏈) for op in 運算子]       # ⑤ 對立：每個誘答一個 ⚑
                    if 答.字母 not in 母版.選項:
                        yield 駁回(母版, "母版沒答到")
                    elif 計算(式) != 新題.正解:
                        yield 駁回(母版, "式算不出正解")
                    elif not 新鎖.題幹看得到:
                        yield 駁回(母版, "新鎖要寫成題幹看得到的 ▶ 呼叫點")
                    elif not 唯一(式, 誘答):
                        yield 駁回(母版, "兩個選項同時成立")
                    elif 新題.讀法.是主題名詞:
                        yield 駁回(母版, "讀法要寫成問法，不是主題名詞")
                    elif 新鎖 not in 鏈:
                        區.謎團.append(新題); break         # √2：算不出的題存回區頭，不硬湊
                    andOnlyIf 答到 and 算得出 and 看得到 and 唯一:
                        yield 印題(新題, 新鎖.動作); break
            for A, B in 區.zip:
                if swap(A.引用句) != B.引用句 or len(swap.運算子) != 1:
                    yield 駁回((A, B), "zip 兩題差異不只一個運算子")
            if 區.圖 and not any(題.從圖 for 題 in 區):
                yield 駁回(區, "有圖規格卻沒有題從圖出")
            andOnlyIf 全部通過: yield 交卷(區)
        return wrapper
    return 裝飾'''

CONTRACT = '''契約6A = 契約(鏈 = "ΔE = q + w ≙ 狀態函數只看始末",
              突變 = [方向, 對象])                       # 號給反；系統、外界、宇宙認錯
契約6B = 契約6A.加一圈(鏈 = "w = −P_ext·ΔV ≙ ΔH − ΔE = Δn(g)·RT",
              突變 = [層級])                             # L·atm、kJ、m/s 沒換
契約6C = 契約6B.加一圈(鏈 = "q = m·c·ΔT ≙ Σq = 0 ≙ C = q ÷ ΔT",
              突變 = [必要])                             # 漏了殼、漏除質量、漏加 V初
契約6D = 契約6C.加一圈(鏈 = "q = ξ·ΔH ≙ ξ = min(nᵢ ÷ 係數ᵢ)",
              突變 = [條件])                             # 沒比限量、沒先比相變
契約6E = 契約6D.加一圈(鏈 = "反轉變號 ≙ 乘倍同乘 ≙ 相加")
契約6F = 契約6E.加一圈(鏈 = "ΔH° = ΣνΔH°f(產) − ΣνΔH°f(反) ≙ 標準態元素 = 0")
契約6G = 契約6F.加一圈(鏈 = "E = η·n·ΔH ≙ t = E ÷ P", 突變 = [手誤])
andOnlyIf ⚑ in {對象, 方向, 層級, 條件, 必要, 手誤}                 # 取自改版紀錄

def 交卷(全卷):                         # 一輪刷題 ≙ 元語言考卷＋錯誤預測答案本
    抽 = 輪替(P₁, TTa, TSn, 每格一題, 9／9／8) ＋ 非選(P₁ II-1, II-2)   # P₂：選擇 26＋非選 2
    andOnlyIf 正解字母 == 串[n]          # 串 = CEBDACCDDD AABDDBACBC CBACAC（11-19 實考作答串）
    考卷 = [題Quiz(題.引用句, 題.讀法, 題.新鎖, 題.知識面, 題.母版, 題.選項) for 題 in 抽]
    答案本 = [錯誤預測(題.錨點[:2], 題.值, 題.答, ⚑ = 題.預測錯選, 刪去 = 題.理由, 加 = 題.式) for 題 in 抽]
    andOnlyIf 版面(考卷, 答案本) == 範本: yield 考卷, 答案本'''

PROMPT = '''<b>給 AI 的交接提示｜EE（拍照即用）</b>
左欄是已知人類試題（母版＝種子題），右欄是出題碼。母版按「區」分組：同一區的題共用一條公式鏈。你是考生，也是出題者：作答即出題。
<b>右欄每一區有五個欄位，照順序填</b>
　① 區頭（problem storing）：if 區 == 寫出本區公式鏈；elif zip 成對題；andOnlyIf 圖 照規格畫在 P₂ 考卷；謎團 = 算不出的新題存在這裡
　② 序列：@題 寫 鎖（題幹哪個字鎖住鏈上哪一站）與 答（字母）
　③ 增長：新鎖 ≙ 站 k／K，鎖沿鏈只移一站，寫成題幹看得到的條件（＝現實裡的 ▶ 呼叫點）；出新題寫成引用句「…」
　④ 樞紐（區尾）：每個新題一條可計算的式子 ∴ 正解；程式會逐條算
　⑤ 對立（區尾）：每個誘答標 ⚑ 錯誤類型（對象、方向、層級、條件、必要、手誤）
<b>修飾器</b>　母版沒答到、式算不出正解、新鎖看不到、兩個選項同時成立、讀法是主題名詞、zip 差不只一個運算子、有圖規格卻沒有題從圖出，都駁回重來，最多三次。鎖移出公式鏈外就不出題，寫進 謎團（√2：同構但算不到，留給下一輪）。每題是一個 @題 模組：▶ 呼叫點、0 行前提、回傳值與動作；考卷修飾現實，最小場景見回跑包（總則 2.0.3）。非模組時刻一對一：沒有呼叫點用序列、0 行邊界用增長、兩模組打架用對立、結果不等於回傳用樞紐。
<b>交卷</b>　一輪刷題交兩份，版面照範本 chem6_P2_quiz.pdf、chem6_P2_answers.pdf，另附兩份 .txt，交卷前跑 python tools/check.py chem6 考卷.txt 答案本.txt，全過才交：
　① 元語言考卷（題Quiz）：選擇 26＋非選 2，第 n 格取 P₁／TTa／TSn 其中一份母版的指定題（9／9／8）；正解字母照實考作答串 CEBDACCDDD AABDDBACBC CBACAC。每題四行（2026-12-03 起）：
　　Q格　@題("讀法前半", ["錨點一", "錨點二"], "知識面", "母版題號")　＃ 讀法只寫到疑問詞前；方括號依序列出挖掉的原字
　　　　"去頭去尾的題幹 …"疑問詞？　＃ 只留含錨點的核心，… 只標錨點；不寫答案位置、不寫問句，疑問詞接在引號後
　　　　選項一 ｜ 選項二 ｜ 選項三 ｜ 選項四　＃ 不加 A) B) 字母，依序對應答案本的 A–E
　　　　最小場景：一行中文　＃ 補回去頭時刪掉、但解題要用的條件（數字寫進來）；不洩漏錨點和答案
　　卷面：A4 直式雙欄，固定 2 頁；文字 6.9 pt、數式 7.5 pt；不印 def 讀法()、正解、解析、色塊。排不滿 2 頁就加 zip 雙胞胎題（同機制、換一個變數，母版號加 ′）；超過 2 頁就刪題。
　　zip 兩題：共同讀法只印一次，寫在 zip 註解行（# for A, B in zip([Qa], [Qb])：同機制、換一個變數｜共同讀法：前半"…"疑問詞？）；兩題的 @題 只留錨點（不寫第一格），題幹後不接疑問詞。
　② 錯誤預測答案本：A4 直式單欄、無色塊、無灰線；每題 @題、def return、出題碼一行、⚑ 選 X = 錯誤類型（理由）› 刪去 數值 ≙ 誘答式、+ 式 = 正解式、+ ∴ 作答 ≙ 字母。
<b>本模板供題（P₂ 格 ≙ 母版題號）</b>　{DRAW}'''

def strip(t): return re.sub(r"[{}]", "", t)

def load(tag, modname):
    m = importlib.import_module(modname)
    items = {}
    for q in m.Q: items[q["n"]] = q
    for p in getattr(m, "PART2", []): items[p["n"]] = p
    for z in m.ZONES:
        if "ids" not in z:
            a, b = z["qs"]
            z["ids"] = list(range(a, b + 1)) + [p["n"] for p in getattr(m, "PART2", []) if any(p["n"] == y for _, y, _ in z["zip"])]
    return m, items

def qid(tag, n):
    if tag == "TSn": return n if isinstance(n, str) else f"α{n:02d}"
    return f"Q{n:02d}" if isinstance(n, int) else n

def mother_html(tag, label, q):
    opts = "".join(f'<span class="op">{"ABCDE"[i]}) {E(o)}</span>' for i, o in enumerate(q.get("選", [])))
    tail = f'<div class="ops">{opts}</div>' if opts else '<div class="ops"><i>（非選：寫出算式與終值）</i></div>'
    return f'<div class="mo"><b>{label} {qid(tag, q["n"])}</b>　{E(strip(q["題"]))}{tail}</div>'

def gen_code(tag, q, K, has_fig, zip_b=None):
    sents = re.split(r'(?<=[.?])\s+', strip(q["題"]).strip())
    qs_ = [x for x in sents if x.endswith('?')] or sents[-1:]
    w = ' '.join(re.sub(r'[^A-Za-z0-9 ]', '', qs_[-1]).lower().split()[:3]) or "which"
    head = f'@題("{w}", 鎖=[__________], 答="□"' + (', 從圖=□' if has_fig else '') + ')'
    line2 = f'新鎖 ≙ 站 □／{K} __________ ∴ □　' + (f'「{qid(tag, zip_b)} 套 swap「______」≙「______」〔運算子 □〕」' if zip_b else '「__________ … __________」')
    return head + "\n" + line2

def zone_code(tag, z, has_fig):
    nm, fig = ZN[tag][z["id"]]
    ids = ", ".join(qid(tag, i) for i in z["ids"])
    zips = ", ".join(f"({qid(tag, a)}, {qid(tag, b)})" for a, b, _ in z["zip"])
    head = (f'@ifAndOnlyIf("區 {z["id"]}", 契約{CMAP[tag][z["id"]]})\n'
            f'def 區{z["id"]}():   # {nm}\n'
            f'    if 區 == "______ ≙ ______ ≙ ______"            # ① 區：公式鏈\n'
            f'    elif zip == [{zips}]                            # ① zip\n'
            + (f'    andOnlyIf 圖(y="{fig[0]}", x=[' + ", ".join(f'"{x}"' for x in fig[1]) + '])   # ① 圖：畫在 P₂ 考卷\n' if fig else '    andOnlyIf 圖 == None\n')
            + f'    謎團 = [__________]                              # ① 算不出的新題存這裡\n'
            f'    for q in [{ids}]:')
    tail = "    # ④ 樞紐 △▽　⑤ 對立 ⚑\n" + "\n".join(
        f'    {qid(tag, i)}′ 式 = ________________ ∴ □　⚑ 錯□ = ______' for i in z["ids"])
    return head, tail

def CSS_INNER():
    return CSS + '''
.pi{height:192mm;position:relative;page-break-after:always;overflow:hidden}.pi:last-child{page-break-after:auto}
.top{display:grid;grid-template-columns:58% 42%;font-family:"Noto Sans CJK TC";font-size:8pt;color:#555;border-bottom:.6pt solid #999;padding-bottom:1mm;margin-bottom:.5mm}
.row{display:grid;grid-template-columns:58% 42%}
.row.hd{border-top:1.2pt solid #000;margin-top:1mm;padding-top:.5mm}
.row.it{border-top:.5pt solid #d0d0d0;padding:.4mm 0}
.row.tl{padding:.3mm 0 .8mm}
.row.zb>pre{border-left:1.6pt solid #000}
.row>pre,.rc{border-left:.4pt solid #ccc;padding-left:3mm;font-size:6.4pt;line-height:1.16;margin:0}
.rc pre{font-size:6.4pt;line-height:1.16;margin:0}
.fh{font-family:"Noto Sans CJK TC";font-weight:700;font-size:8.5pt}.zn{font-weight:400;font-size:7.6pt}
.mo{font-family:"Noto Sans","Noto Sans CJK TC";font-size:6.6pt;line-height:1.2;padding-right:3mm}
.ops{margin-top:.3mm}.op{margin-right:3mm;display:inline}
.p{font-size:8.5pt!important;line-height:1.48!important}.cov pre{font-size:6.0pt!important;line-height:1.14!important}
.bx{display:flex;justify-content:space-around;height:180mm;align-items:center;color:#bbb;font-size:260pt;font-weight:200}'''

def build(tag, modname, label, title, fname):
    m, items = load(tag, modname)
    rows, txt = [], []
    for z in m.ZONES:
        nm, fig = ZN[tag][z["id"]]
        # 鏈長 K（站數）沿用資料
        K = len(z["鏈"])
        head, tail = zone_code(tag, z, bool(fig))
        rows.append(f'<div class="row hd"><div class="fh">區 {z["id"]}｜{E(nm)}<br><span class="zn">{len(z["ids"])} 題・公式鏈 {K} 站</span></div><div class="rc"><pre>{code_hl(head)}</pre></div></div>')
        txt += ["", f"# ══ 區 {z['id']}｜{nm} ══", *head.split("\n")]
        zb = {b: a for a, b, _ in z["zip"]}; za = {a for a, b, _ in z["zip"]}
        for i in z["ids"]:
            q = items[i]
            code = gen_code(tag, q, K, bool(fig), zb.get(i))
            rows.append(f'<div class="row it{" zb" if i in zb or i in za else ""}">{mother_html(tag, label, q)}<pre>{code_hl(code)}</pre></div>')
            txt += ["", f"    # 母版｜{label} {qid(tag, i)}", '    """' + strip(q["題"])] + [f'    {"ABCDE"[k]}) {o}' for k, o in enumerate(q.get("選", []))]
            txt[-1] += '"""'
            txt += ["    " + l for l in code.split("\n")]
        rows.append(f'<div class="row tl"><div></div><pre>{code_hl(tail)}</pre></div>')
        txt += [""] + tail.split("\n")
    css = CSS_INNER()
    meas = "".join(f'<div class="m">{h}</div>' for h in rows)
    open(os.path.join(OUT, "meas6.html"), "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}body{{width:275mm}}</style></head><body>{meas}'
        '<script>document.querySelectorAll(".m").forEach(e=>e.setAttribute("data-h",e.getBoundingClientRect().height));</script></body></html>')
    dom = subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--dump-dom", "file://" + os.path.join(OUT, "meas6.html")], capture_output=True, text=True).stdout
    hs = [float(x) for x in re.findall(r'data-h="([\d.]+)"', dom)]
    assert len(hs) == len(rows), (len(hs), len(rows))
    LIM = 192 * 96 / 25.4 - 34
    pages = [[]]; used = 0
    for i, (h, px) in enumerate(zip(rows, hs)):
        nxt = hs[i + 1] if "row hd" in h and i + 1 < len(hs) else 0
        if used + px + nxt > LIM and pages[-1]: pages.append([]); used = 0
        pages[-1].append(h); used += px
    blank = (len(pages) + 1) % 2 == 1
    TOT = len(pages) + 1 + (1 if blank else 0)
    inner = [f'<div class="pi"><div class="top"><div>母版｜已知人類試題（{label}）</div><div style="padding-left:3mm">出題碼｜作答即出題（① 區頭 ② 序列 ③ 增長 ④ 樞紐 ⑤ 對立）</div></div>{"".join(p)}<div class="edge">{title}｜{k + 2} / {TOT}</div></div>'
             for k, p in enumerate(pages)]
    if blank:
        inner.append(f'<div class="pi"><div class="bx"><span>〈</span><span>〉</span><span>〈</span><span>〉</span></div><div class="edge">{title}｜{TOT} / {TOT}</div></div>')
    nq = sum(len(z["ids"]) for z in m.ZONES)
    d = DRAW[tag]
    if tag == "TTa": dl = f"{len(d)} 題：" + " ".join(f"格{s}≙Q{q:02d}" for s, q in d)
    elif tag == "TSn": dl = f"{len(d)} 題：" + " ".join(f"格{s}≙α{s:02d}" for s in d)
    else: dl = f"{len(d)} 題：" + " ".join((f"格{s}≙Q{s:02d}" if isinstance(s, int) else f"非選≙{s}") for s in d)
    cover_left = (f'<div class="cov"><h1>{title}</h1>'
                  f'<div class="sub">左側掛人類母版（{label}，{nq} 題，{len(m.ZONES)} 區）｜右側出題碼：作答即出題｜交卷＝元語言考卷＋錯誤預測答案本</div>'
                  '<pre>' + code_hl("1. if-elif-andOnlyIf｜出題修飾器（五個欄位）\n" + DECOR) + '</pre><pre style="margin-top:1.2mm">' +
                  code_hl("2. if-elif-andOnlyIf｜契約一圈一圈加上去\n" + CONTRACT) + "</pre></div>")
    cover = page(cover_left, f'<div class="p">{PROMPT.replace("{DRAW}", dl)}</div>', f"{title}｜1 / {TOT}")
    open(fname + ".html", "w").write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{cover}{"".join(inner)}</body></html>')
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={fname}.pdf", fname + ".html"], capture_output=True)
    pg = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", fname + ".pdf"], capture_output=True, text=True).stdout).group(1)
    print(fname, "頁數", pg, "（預期", TOT, "）")
    return [f"# ═══════ 母版：{label}（{nq} 題，{len(m.ZONES)} 區）═══════", "# P₂ 抽題表：" + dl] + txt

out = ["普化 Ch6｜母版 × 出題碼（區記錄版）｜作答即出題（P₁ 28＋TTa 48＋TSn 34）",
       re.sub(r"<[^>]+>", "", PROMPT).replace("{DRAW}", "見各模板段首"), "",
       "1. if-elif-andOnlyIf｜出題修飾器（五個欄位）", DECOR, "", "2. if-elif-andOnlyIf｜契約一圈一圈加上去", CONTRACT]
os.makedirs(os.path.join(OUT, "tpl"), exist_ok=True)
for tag, mod, label, title in [("P1", "p1data", "P₁", "普化 Ch6 P₁ 母版 × 出題碼"),
                               ("TTa", "ttadata", "TTa", "普化 Ch6 TTa 母版 × 出題碼"),
                               ("TSn", "tsndata", "TSn", "普化 Ch6 TSn 母版 × 出題碼")]:
    out += [""] + build(tag, mod, label, title, os.path.join(OUT, "tpl", f"template_Ch6_{tag}"))
open(os.path.join(OUT, "tpl", "templates_Ch6_all.txt"), "w").write("\n".join(out))
