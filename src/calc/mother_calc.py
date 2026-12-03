# 微積分期末｜三份母版 × 出題碼（區記錄版）：左欄人類母版（種子題），右欄 AI 出題碼（五個欄位）
import html, re, json, subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.environ.get("OUT", os.path.join(HERE, "out")); os.makedirs(OUT, exist_ok=True)
E = html.escape
_ns = {}; _lib = os.path.join(HERE, "pr5d_lib.py")
if not os.path.exists(_lib): _lib = os.path.join(HERE, "..", "chem6", "pr5d_lib.py")
exec(open(_lib).read(), _ns)
code_hl, CSS, page = _ns["code_hl"], _ns["CSS"], _ns["page"]
from calcdata import ALL, RING, TSN_KEY
KCSS = "file://" + os.path.join(HERE, "node_modules/katex/dist/katex.min.css")

# ── 數式：$…$ 交給 KaTeX 一次算完 ──
def maths(s): return re.findall(r"\$(.+?)\$", s)
pool = []
for T in ALL:
    for q in T["items"]:
        for s in [q["題"]] + q.get("選", []) + [q.get("答", "")]: pool += maths(s)
pool = sorted(set(pool))
json.dump(pool, open("/tmp/kin.json", "w"))
subprocess.run(["node", os.path.join(HERE, "katex_batch.js"), "/tmp/kin.json", "/tmp/kout.json"], check=True)
KX = dict(zip(pool, json.load(open("/tmp/kout.json"))))
bad = [k for k, v in KX.items() if v.startswith("ERR")]
assert not bad, bad
def R(s):  # 混排：文字跳脫、數式換成 KaTeX
    parts = re.split(r"\$(.+?)\$", s)
    return "".join(KX[p] if i % 2 else E(p) for i, p in enumerate(parts))
def plain(s):  # 給 .txt 用：保留 TeX
    return s

FAM = {"F1": "差商定義", "F2": "鏈鎖前提", "F3": "變底變指", "F4": "隱微分", "F5": "均值定理", "F6": "法則邊界",
       "F7": "∞−∞", "F8": "1^∞", "F9": "臨界數", "F10": "極值", "F11": "單調", "F12": "凹性", "F13": "漸近線", "F14": "法則改寫"}

DECOR = '''def ifAndOnlyIf(區, 契約, 上限=3):            # 出題修飾器：一區 ≙ 一條公式鏈
    鏈, 運算子 = 契約.鏈, 契約.突變
    def 裝飾(區函式):
        def wrapper():
            # ① problem storing（區頭）：區、zip、圖，都是存題的地方
            if 區.鏈 is None: 鏈 = yield 區.寫出公式鏈()       # if 區
            elif 區.zip: 對 = yield 區.zip                    # elif zip
            andOnlyIf 區.圖: 圖 = yield 區.畫圖()               # andOnlyIf 圖
            for 母版 in 區函式():                             # for q in [...]：左欄人類母版
                for 次 in range(上限):
                    答 = yield 母版.作答(鏈)                  # ② 序列：先答母版
                    新鎖 = 答.鎖.移一站(鏈)                   # ③ 增長：鎖移一站＝▶ 呼叫點
                    式 = 鏈.往下游推(新鎖)                    # ④ 樞紐：新題的可計算式
                    誘答 = [op(式, 鏈) for op in 運算子]       # ⑤ 對立：每個誘答一個 ⚑
                    if 答.終值 != 母版.答:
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

CONTRACT = '''契約F1  = 契約(鏈 = "f′(a) = lim [f(a+h) − f(a)] ÷ h ≙ D₋ = D₊",
               突變 = [條件, 對象])                  # 只接值沒接斜率；左差商用錯段
契約F14 = 契約F1.加一圈(鏈 = "先改寫成冪 ≙ 再套法則",
               突變 = [分工])                        # 不先約分就硬套商法則
契約F2  = 契約F14.加一圈(鏈 = "(g∘f)′ = g′(f)·f′ ≙ 前提：f′ 存在 ≙ ln y = g·ln f",
               突變 = [範圍])                        # f′ 不存在 ⇏ (g∘f)′ 不存在
契約F4  = 契約F2.加一圈(鏈 = "兩邊對 x 微分 ≙ y′ 當未知 ≙ 再微一次代回",
               突變 = [手誤])                        # 漏乘 y′、號抄反
契約F5  = 契約F4.加一圈(鏈 = "MVT 前提：連續＋可微 ≙ 前提不成立 ≠ 結論不成立",
               突變 = [必要])                        # 把充分條件當必要
契約F6  = 契約F5.加一圈(鏈 = "先驗 0/0、∞/∞ ≙ ∞ − ∞ 通分 ≙ 1^∞ 取 ln",
               突變 = [層級])                        # 已非不定型還再用羅必達
契約F9  = 契約F6.加一圈(鏈 = "f′ = 0 或不存在 ≙ 一階檢定 ≙ 端點比大小",
               突變 = [必要])                        # 漏掉 f′ 不存在的臨界數
契約F11 = 契約F9.加一圈(鏈 = "f′ 號 ≙ 單調 ≙ f″ 號 ≙ 凹性 ≙ lim ≙ 漸近線",
               突變 = [方向])                        # f″ 分子號寫反
andOnlyIf ⚑ in {對象, 分工, 條件, 層級, 必要, 方向, 範圍, 手誤}   # 取自改版紀錄

def 交卷(全卷):                         # 一輪刷題 ≙ 元語言考卷＋錯誤預測答案本
    抽 = 輪替(P₁, TT, TSn, 同族同格, 7／7／6) ＋ 計算(TSn 計一, 計二)   # P₂：選擇 20＋計算 2
    andOnlyIf 第 n 格的族 == TT 第 n 題的族          # 格 1–20 ≙ F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13
    考卷 = [題Quiz(題.引用句, 題.讀法, 題.新鎖, 題.族, 題.母版, 題.選項) for 題 in 抽]
    答案本 = [錯誤預測(題.錨點[:2], 題.值, 題.答, ⚑ = 題.預測錯配, 刪去 = 題.理由, 加 = 題.式) for 題 in 抽]
    andOnlyIf 版面(考卷, 答案本) == 範本: yield 考卷, 答案本'''

PROMPT = '''<b>給 AI 的交接提示｜EE（拍照即用）</b>
這是微積分期末的母版 × 出題碼。左欄是已知人類試題（母版＝種子題），右欄是出題碼。母版按「區」分組：同一區的題共用一條公式鏈，族碼沿用 EE 62 筆（F1 差商定義 … F14 法則改寫）。你是考生，也是出題者：作答即出題。
<b>右欄每一區有五個欄位，照順序填</b>
　① 區頭（problem storing）：if 區 == 寫出本區公式鏈；elif zip 成對題；andOnlyIf 圖 照規格畫在 P₂ 考卷；謎團 = 算不出的新題存在這裡
　② 序列：@題 寫 鎖（題幹哪個字鎖住鏈上哪一站）與 答（終值或字母）
　③ 增長：新鎖 ≙ 站 k／K，鎖沿鏈只移一站，寫成題幹看得到的條件（＝現實裡的 ▶ 呼叫點）；出新題寫成引用句「…」
　④ 樞紐（區尾）：每個新題一條可計算的式子 ∴ 正解；代數題要能代數字驗算
　⑤ 對立（區尾）：每個誘答標 ⚑ 錯誤類型（對象、分工、條件、層級、必要、方向、範圍、手誤）
<b>修飾器</b>　母版沒答到、式算不出正解、新鎖看不到、兩個選項同時成立、讀法是主題名詞、zip 差不只一個運算子、有圖規格卻沒有題從圖出，都駁回重來，最多三次。鎖移出公式鏈外就不出題，寫進 謎團（√2：同構但算不到，留給下一輪）。每題是一個 @題 模組：▶ 呼叫點、0 行前提、回傳值與動作；考卷修飾現實，最小場景見回跑包（總則 2.0.3）。非模組時刻一對一：沒有呼叫點用序列、0 行邊界用增長、兩模組打架用對立、結果不等於回傳用樞紐。
<b>交卷</b>　一輪刷題交兩份，版面照普化 Ch6 的 P₂ 範本，另附兩份 .txt：
　① 元語言考卷（題Quiz）：非選 20＋計算 2（全部非選），第 n 格的族 ＝ TT 第 n 題的族，從 P₁／TT／TSn 輪流取（7／7／6）。每題四行（2026-12-03 起）：
　　Q格　@題("讀法前半", ["錨點一", "錨點二"], "族碼", "母版題號")　＃ 讀法只寫到疑問詞前；方括號依序列出挖掉的原字
　　　　"去頭去尾的題幹 …"疑問詞？　＃ 只留含錨點的核心，… 只標錨點；不寫答案位置、不寫問句，疑問詞接在引號後
　　　　0–4 行通式（不代本題數字）　＃ 微積分沒有選項，這一行換成 0–4 行
　　　　最小場景：一行中文　＃ 補回去頭時刪掉、但解題要用的條件（數字寫進來）；不洩漏錨點和答案
　　卷面：A4 直式雙欄，固定 2 頁；文字 6.9 pt、數式 7.5 pt；不印 def 讀法()、正解、解析、色塊。排不滿 2 頁就加 zip 雙胞胎題（同機制、換一個變數，母版號加 ′）；超過 2 頁就刪題。
　　zip 兩題：共同讀法只印一次，寫在 zip 註解行（# for A, B in zip([Qa], [Qb])：同機制、換一個變數｜共同讀法：前半"…"疑問詞？）；兩題的 @題 只留錨點（不寫第一格），題幹後不接疑問詞。
　② 錯誤預測答案本：A4 直式單欄、無色塊、無灰線；每題 @題、def return、出題碼一行、⚑ 選 X = 錯誤類型（理由）› 刪去 數值 ≙ 誘答式、+ 式 = 正解式、+ ∴ 作答 ≙ 字母。
<b>本模板供題（P₂ 格 ≙ 母版題號）</b>　{DRAW}'''

# P₂ 抽題：格 n 的族 = TT 第 n 題的族
DRAW = {"P1": [(1, 1), (3, 10), (4, 16), (5, 18), (7, 21), (12, 14), (16, 17)],
        "TT": [(2, 2), (6, 6), (9, 9), (10, 10), (13, 13), (15, 15), (18, 18)],
        "TSn": [(8, 8), (11, 11), (14, 14), (17, 17), (19, 19), (20, 20), ("計", "計一"), ("計", "計二")]}

def qid(T, n): return f'{T["pfx"]}{n:02d}' if isinstance(n, int) else f'{T["pfx"]}{n}'

def mother_html(T, q):
    opts = "".join(f'<span class="op">({"ABCDE"[i]}) {R(o)}</span>' for i, o in enumerate(q.get("選", [])))
    tail = f'<div class="ops">{opts}</div>' if opts else '<div class="ops"><i>（非選：寫出推導與終值）</i></div>'
    return f'<div class="mo"><b>{qid(T, q["n"])}</b> <span class="fz">{q["族"]} {FAM[q["族"]]}</span>　{R(q["題"])}{tail}</div>'

def gen_code(T, q, K, has_fig, zip_b=None):
    head = f'@題("{q["讀"]}", 鎖=[__________], 答="□"' + (', 從圖=□' if has_fig else '') + ')'
    line2 = f'新鎖 ≙ 站 □／{K} __________ ∴ □　' + (f'「{qid(T, zip_b)} 套 swap「______」≙「______」〔運算子 □〕」' if zip_b is not None else '「__________ … __________」')
    return head + "\n" + line2

def zone_code(T, z, fig):
    ids = ", ".join(qid(T, i) for i in z["ids"])
    zips = ", ".join(f"({qid(T, a)}, {qid(T, b)})" for a, b, _ in z["zip"])
    head = (f'@ifAndOnlyIf("區 {z["id"]}", 契約{z["契約"]})\n'
            f'def 區{z["id"]}():   # {z["名"]}\n'
            f'    if 區 == "______ ≙ ______ ≙ ______"            # ① 區：公式鏈\n'
            f'    elif zip == [{zips}]                            # ① zip\n'
            + (f'    andOnlyIf 圖(y="{fig[0]}", x=[' + ", ".join(f'"{x}"' for x in fig[1]) + '])   # ① 圖：畫在 P₂ 考卷\n' if fig else '    andOnlyIf 圖 == None\n')
            + f'    謎團 = [__________]                              # ① 算不出的新題存這裡\n'
            f'    for q in [{ids}]:')
    tail = "    # ④ 樞紐 △▽　⑤ 對立 ⚑\n" + "\n".join(
        f'    {qid(T, i)}′ 式 = ________________ ∴ □　⚑ 錯□ = ______' for i in z["ids"])
    return head, tail

CSSI = CSS + '''
.pi{height:192mm;position:relative;page-break-after:always;overflow:hidden}.pi:last-child{page-break-after:auto}
.top{display:grid;grid-template-columns:58% 42%;font-family:"Noto Sans CJK TC";font-size:8pt;color:#555;border-bottom:.6pt solid #999;padding-bottom:1mm;margin-bottom:.5mm}
.row{display:grid;grid-template-columns:58% 42%}
.row.hd{border-top:1.2pt solid #000;margin-top:1mm;padding-top:.5mm}
.row.it{border-top:.5pt solid #d0d0d0;padding:.5mm 0}
.row.tl{padding:.3mm 0 .8mm}
.row.zb>pre{border-left:1.6pt solid #000}
.row>pre,.rc{border-left:.4pt solid #ccc;padding-left:3mm;font-size:6.4pt;line-height:1.16;margin:0}
.rc pre{font-size:6.4pt;line-height:1.16;margin:0}
.fh{font-family:"Noto Sans CJK TC";font-weight:700;font-size:8.5pt}.zn{font-weight:400;font-size:7.6pt}
.mo{font-family:"Noto Sans","Noto Sans CJK TC";font-size:7.4pt;line-height:1.45;padding-right:3mm}
.mo .katex{font-size:1.08em}.fz{font-family:"Noto Sans CJK TC";font-size:6.4pt;color:#666}
.ops{margin-top:.3mm}.op{margin-right:3.5mm;display:inline-block}
.p{font-size:8.3pt!important;line-height:1.46!important}.cov pre{font-size:6.0pt!important;line-height:1.14!important}
.bx{display:flex;justify-content:space-around;height:180mm;align-items:center;color:#bbb;font-size:260pt;font-weight:200}'''
HEAD = f'<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{KCSS}"><style>{CSSI}'

def build(T, title, fname):
    items = {q["n"]: q for q in T["items"]}
    rows, txt = [], []
    for z in T["zones"]:
        fig = z["圖"]; K = len(z["鏈"])
        head, tail = zone_code(T, z, fig)
        rows.append(f'<div class="row hd"><div class="fh">區 {z["id"]}｜{E(z["名"])}<br><span class="zn">{len(z["ids"])} 題・公式鏈 {K} 站・契約{z["契約"]}</span></div><div class="rc"><pre>{code_hl(head)}</pre></div></div>')
        txt += ["", f"# ══ 區 {z['id']}｜{z['名']} ══", "# 公式鏈：" + " ≙ ".join(z["鏈"]), *head.split("\n")]
        zb = {b: a for a, b, _ in z["zip"]}; za = {a for a, b, _ in z["zip"]}
        for i in z["ids"]:
            q = items[i]
            code = gen_code(T, q, K, bool(fig), zb.get(i))
            rows.append(f'<div class="row it{" zb" if i in zb or i in za else ""}">{mother_html(T, q)}<pre>{code_hl(code)}</pre></div>')
            txt += ["", f"    # 母版｜{qid(T, i)}｜{q['族']} {FAM[q['族']]}", '    """' + plain(q["題"])] + [f'    ({"ABCDE"[k]}) {o}' for k, o in enumerate(q.get("選", []))]
            txt[-1] += '"""'
            txt += ["    " + l for l in code.split("\n")]
        rows.append(f'<div class="row tl"><div></div><pre>{code_hl(tail)}</pre></div>')
        txt += [""] + tail.split("\n")
    meas = "".join(f'<div class="m">{h}</div>' for h in rows)
    mp = os.path.join(OUT, "meas.html")
    open(mp, "w").write(HEAD + 'body{width:275mm}</style></head><body>' + meas +
        '<script>document.querySelectorAll(".m").forEach(e=>e.setAttribute("data-h",e.getBoundingClientRect().height));</script></body></html>')
    dom = subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=4000", "--dump-dom", "file://" + mp], capture_output=True, text=True).stdout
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
    inner = [f'<div class="pi"><div class="top"><div>母版｜已知人類試題（{T["label"]}）</div><div style="padding-left:3mm">出題碼｜作答即出題（① 區頭 ② 序列 ③ 增長 ④ 樞紐 ⑤ 對立）</div></div>{"".join(p)}<div class="edge">{title}｜{k + 2} / {TOT}</div></div>'
             for k, p in enumerate(pages)]
    if blank:
        inner.append(f'<div class="pi"><div class="bx"><span>〈</span><span>〉</span><span>〈</span><span>〉</span></div><div class="edge">{title}｜{TOT} / {TOT}</div></div>')
    nq = len(T["items"])
    dl = f"{len(DRAW[T['tag']])} 題：" + " ".join((f"格{s}≙{qid(T, q)}" if s != "計" else f"計算≙{qid(T, q)}") for s, q in DRAW[T["tag"]])
    cover_left = (f'<div class="cov"><h1>{title}</h1>'
                  f'<div class="sub">左側掛人類母版（{E(T["src"])}，{len(T["zones"])} 區）｜右側出題碼：作答即出題｜交卷＝元語言考卷＋錯誤預測答案本</div>'
                  '<pre>' + code_hl("1. if-elif-andOnlyIf｜出題修飾器（五個欄位）\n" + DECOR) + '</pre><pre style="margin-top:1.2mm">' +
                  code_hl("2. if-elif-andOnlyIf｜契約一圈一圈加上去\n" + CONTRACT) + "</pre></div>")
    cover = page(cover_left, f'<div class="p">{PROMPT.replace("{DRAW}", dl)}</div>', f"{title}｜1 / {TOT}")
    open(fname + ".html", "w").write(HEAD + '</style></head><body>' + cover + "".join(inner) + '</body></html>')
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=4000", "--no-pdf-header-footer", f"--print-to-pdf={fname}.pdf", "file://" + fname + ".html"], capture_output=True)
    pg = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", fname + ".pdf"], capture_output=True, text=True).stdout).group(1)
    print(fname, "頁數", pg, "（預期", TOT, "）")
    key = ["# 正解：" + "　".join(f"{qid(T, q['n'])} {q['答']}" for q in T["items"] if q.get("答"))]
    return [f"# ═══════ 母版：{T['label']}（{T['src']}，{len(T['zones'])} 區）═══════", "# P₂ 抽題表：" + dl] + txt + [""] + key

out = ["微積分期末｜母版 × 出題碼（區記錄版）｜作答即出題（P₁ 22＋TT 20＋TSn 22）",
       re.sub(r"<[^>]+>", "", PROMPT).replace("{DRAW}", "見各模板段首"), "",
       "1. if-elif-andOnlyIf｜出題修飾器（五個欄位）", DECOR, "", "2. if-elif-andOnlyIf｜契約一圈一圈加上去", CONTRACT]
for T, title, fn in [(ALL[0], "微積分 P₁ 母版 × 出題碼", "calc_template_P1"),
                     (ALL[1], "微積分 TT 母版 × 出題碼", "calc_template_TT"),
                     (ALL[2], "微積分 TSn 母版 × 出題碼", "calc_template_TSn")]:
    out += [""] + build(T, title, os.path.join(OUT, fn))
open(os.path.join(OUT, "calc_templates_all.txt"), "w").write("\n".join(out))
