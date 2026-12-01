import html, re
E = html.escape
REG = [
    ('I.01', '公式與圖形', [('Q80', 'density'), ('Q56', '1-g')]),
    ('II.01', 'STP 比序與換算', [('Q46', 'highest density'), ('Q55', 'Ar 1.78 g/L'), ('Q52', '1.12 L→d'),
                             ('Q53', '1.12 L→M'), ('Q57', '250. mL'), ('Q65', 'N2, STP')]),
    ('III.01', '單態求 d 與反求 M', [('Q64', '29.0 g/mol'), ('Q144', '0.850 atm'), ('Q135', 'F2, 26°C'),
                                ('Q63', '3.54 g'), ('Q77', 'B/H'), ('Q61', 'CH2')]),
    ('IV.01', '條件核對', [('Q66', '17.90 g'), ('Q71', '1000°C, 10. torr'), ('Q145', 'false')]),
]
DECOR = '''def ifAndOnlyIf(區號, 契約實例, 上限=3):
    if not 契約實例.具備("錨點","問","字跡","橋","≙","選項"):
        raise 契約不全(區號)
    def 裝飾(題組):
        def wrapper():
            g, 值 = 題組(), None
            yield f"[{區號}] 觸覺稿"
            while True:
                try: 訊號 = g.send(值)
                except StopIteration: return
                要點 = 契約實例.出題者(訊號)       # 對話一寫下的預期
                筆, 橋 = yield 訊號                 # 對話二交回的作答
                for 次 in range(上限):
                    if 空白(筆) or 空白(橋):
                        筆, 橋 = yield 駁回(訊號, "未落筆")
                    elif not 錨在題幹(訊號):
                        筆, 橋 = yield 駁回(訊號, "種子被改")
                    elif not 對應((筆, 橋), 要點):
                        錯步簿.記(訊號, (筆, 橋), 要點)
                        筆, 橋 = yield 駁回(訊號, 要點)
                    andOnlyIf 非空(筆, 橋) and 錨在題幹(訊號)
                              and 對應((筆, 橋), 要點):
                        值 = 正規化((筆, 橋), 要點); break
                else: 值 = (訊號, "待查")
        return wrapper
    return 裝飾'''
CONTRACT = '''契約PR = 契約(("錨點","問","字跡","橋","≙","選項"))   # 本卷＝AI 版 Personal Reality
if 契約PR.具備("錨點","問","字跡","橋","≙","選項"):
    契約I   = 契約PR.加一圈(規則)            # 規則＝上一輪留下的清單（第一輪為空）
    契約II  = 契約I.加一圈(區I.錯步簿 ∴ 規則)
    契約III = 契約II.加一圈(區II.錯步簿 ∴ 規則)
    契約IV  = 契約III.加一圈(區III.錯步簿 ∴ 規則)
elif not 契約PR.具備(...):
    yield 駁回("PR", "基底契約不全")
andOnlyIf (錨點 全數留在題幹 and 每筆 ≙ 推到選項 and 每筆 刪去 解釋誘答)

def 印卷(全卷):                              # 產物＝新的 Personal Reality 卷
    for 題 in 全卷: yield 題.問               # 只印題幹＋A–E；17 筆＋else 長出的新題
    答案串 = "".join(題.選項 for 題 in 全卷)   # 只交給現場刷題者，不印在卷上'''
PROMPT = '''<b>給 AI 的交接提示｜EE（拍照即用）</b>
這是普化 5D 的 if-elif-andOnlyIf 試卷。每一筆只給種子：題號＋題幹錨點（錨：[…]），其餘全空。你自己出題、自己作答，再讓修飾器查你。
<b>對話一｜出題者</b>　逐區寫 [問]：題幹必須原樣含錨點，給 A–E，埋一個突變誘答；同時寫下 要點（預期 字跡、選項）。else 分支用 改錨 長一題新題。
<b>對話二｜作答者</b>　開新對話，只貼 [問]。填 字跡、≙（推理）、刪去（誘答錯在哪一字）、選項；再把區頭 串 填好。
<b>回到對話一｜修飾器</b>　把作答貼回去跑 ifAndOnlyIf：駁回就記進 錯步簿，改成「遇到 X 先查 Y」規則；下一區出題前先套用（契約一圈一圈加上去）。
<b>交卷</b>　輸出 ① 印卷()：只有題幹與選項的新 Personal Reality 卷　② 答案串＋要點　③ 錯步簿／規則／新題。
我手上的 5D 原稿是答案本：比 要點 與 ≙ 的步驟，不比數字。'''

def code_hl(t):
    out = []
    for l in t.split('\n'):
        e = E(l)
        e = re.sub(r'(#.*)$', r'<span class="c">\1</span>', e)
        e = re.sub(r'^(\s*)(@ifAndOnlyIf)', r'\1<span class="d">\2</span>', e)
        e = re.sub(r'\b(def|for|in|if|elif|else|while|try|except|yield|return|break|raise|not|and|or|andOnlyIf)\b', r'<b>\1</b>', e)
        e = re.sub(r'(_{4,}|□)', r'<span class="u">\1</span>', e)
        e = re.sub(r'(錨：\[[^\]]*\])', r'<span class="s">\1</span>', e)
        out.append(e)
    return '\n'.join(out)

n = 0
def region(code, fam, items):
    global n
    v = code.replace('.', '_')
    head = (f'{code} if 族 == "{fam}"\n'
            f'串 = "{"_" * (len(items) + 1)}"                          # 作答者交卷後填\n'
            f'@ifAndOnlyIf("{code}", 契約{code.split(".")[0]})\n'
            f'def 區{v}():\n'
            f'  for q in [{", ".join(chr(34) + q + chr(34) for q, _ in items)}]:\n'
            f'    筆跡, 橋 = yield q')
    blocks = [head]
    for i, (q, a) in enumerate(items):
        n += 1
        kw = 'if' if i == 0 else 'elif'
        blocks.append(
            f'       {kw}("{q} ≜ ________________"):          # ≜＝自己替這題命名\n'
            f'          錨：[{a}]                                  # 種子：原樣留在題幹\n'
            f'          [問] 第{n:03d}筆 = yield "________________________"   # 題幹＋A–E\n'
            f'          字跡, 目標選項 = "________________", "□"\n'
            f'          ≙ ______________________________________\n'
            f'          刪去：__________________________________     # 誘答錯在哪一字')
    blocks.append(
        '       else:\n'
        '          [問] 新題 = yield 改錨(錨)                  # 改題幹一字 ∴ 錯度量成立\n'
        '     選項 = yield (筆跡, 橋)')
    return blocks

def page(left, right, label):
    return f'<div class="pg"><div class="L">{left}</div><div class="R">{right}</div><div class="edge">{label}</div></div>'

def inner(regs, label, extra=''):
    L = []; seeds = []
    for code, fam, items in regs:
        bl = region(code, fam, items)
        L.append('<pre class="hd">' + code_hl(bl[0]) + '</pre>')
        L += ['<pre class="it">' + code_hl(b) + '</pre>' for b in bl[1:]]
        seeds.append(f'<div class="sh">{code}｜{fam}</div>' + ''.join(
            f'<div class="sd"><b>{q}</b> ▶ 「{E(a)}」</div>' for q, a in items))
    if extra: L.append(extra)
    R = '<div class="seeds">' + ''.join(seeds) + '</div><div class="box"><span>〈</span><span>〉</span></div>'
    return page(''.join(L), R, label)

EVO = '''<pre class="it">''' + code_hl('''# ═══ 自我進化：每跑完一區輸出，下一區先 import ═══
from 區 import 錯步簿, 規則, 新題
錯步簿 = [  # (題號, 出題者預期, 作答者實寫, 斷在哪一步)
    ("____", "________", "________", "________"),
]
規則 = [    # 每條錯步改寫成一條；三輪沒用到就刪
    "遇到 ________ 先查 ________",
]
新題 = [    # else 分支長出的題 ∴ 下一輪 P₁
    ("____", "改 ____ ↵ ____", "________________"),
]
yield 印卷(全卷), 答案串, (錯步簿, 規則, 新題)''') + '</pre>'

CSS = '''@page{size:A4 landscape;margin:8mm 10mm}
body{margin:0;font-family:"Noto Sans Mono CJK TC",monospace;color:#111}
.pg{height:192mm;display:grid;grid-template-columns:57% 43%;column-gap:5mm;position:relative;page-break-after:always;overflow:hidden}
.pg:last-child{page-break-after:auto}
pre{margin:0;white-space:pre-wrap;font-size:7.1pt;line-height:1.3}
pre.it{border-top:.5pt solid #d0d0d0;padding:1.1mm 0 1.1mm}
pre.hd{font-weight:400;padding-bottom:.6mm;margin-top:1.5mm}
.c{color:#888}.d{color:#8a1538;font-weight:700}.u{color:#aaa}.s{color:#0b4f8a;font-weight:700}
.R{display:flex;flex-direction:column;border-left:.4pt solid #ccc;padding-left:4mm}
.seeds{font-size:8pt;line-height:1.5;font-family:"Noto Sans CJK TC"}.sh{font-weight:700;margin-top:1.5mm}.sd b{display:inline-block;width:11mm}
.box{flex:1;display:flex;justify-content:space-between;align-items:stretch;margin-top:3mm;color:#bbb;font-size:150pt;line-height:1;font-weight:200;overflow:hidden}
.box span{display:flex;align-items:center}
.edge{position:absolute;right:0;bottom:0;font-size:7.5pt;color:#666}
h1{font-family:"Noto Sans CJK TC";font-size:15pt;margin:0 0 1mm}.sub{font-family:"Noto Sans CJK TC";font-size:8.5pt;color:#555;margin-bottom:2mm}
.p{border:1.6pt solid #111;padding:3mm 4mm;font-family:"Noto Sans CJK TC";font-size:9.3pt;line-height:1.6;white-space:pre-wrap}
.cov pre{font-size:7.2pt;line-height:1.3}'''

