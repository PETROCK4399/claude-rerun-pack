# 水龍頭：重寫 packs/index.html —— 打開就能拿卷，不用進倉庫的資料夾撈
# 每次驗收（ingest）排完新卷後重跑；GitHub Pages 網址：https://petrock4399.github.io/claude-rerun-pack/packs/
import datetime, html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); P = os.path.join(R, "packs")
E = html.escape; U = lambda p: urllib.parse.quote(p)
NAME = {"bio": "普生", "chem6": "普化 Ch6", "chem7": "普化 Ch7", "chem8": "普化 Ch8", "calc": "微積分"}
ORDER = ["bio", "chem6", "chem7", "chem8", "calc"]

REG_P = os.path.join(P, "卷冊.json")
REG = json.load(open(REG_P)) if os.path.exists(REG_P) else {"目前": {"學期": "?", "段考": "?"}, "卷": {}}
SMP_P = os.path.join(P, "樣本.json")
SMP = json.load(open(SMP_P))["紀錄"] if os.path.exists(SMP_P) else []

def tag(t):
    """卷的學期／段考標籤；沒登記過的新卷自動補成「目前」。"""
    if t not in REG["卷"]: REG["卷"][t] = dict(REG["目前"])
    g = REG["卷"][t]; return f'{g["學期"]}｜{g["段考"]}'

def papers(s):
    d = os.path.join(P, s, "卷"); fs = set(os.listdir(d)) if os.path.isdir(d) else set()
    stems = {f[:-4] for f in fs if f.endswith(".pdf") and not f.endswith("_answers.pdf")}
    def key(t):   # ChatGPT 的 P2_NN 由新到舊排前面，其次是帶日期的卷
        m = re.search(r"_P2_(\d+)$", t); d8 = re.search(r"(\d{8})", t)
        return (0, -int(m.group(1))) if m else (1, -int(d8.group(1)) if d8 else 0)
    out = []
    for t in sorted(stems, key=key):
        ans = next((f for f in (t + "_answers.pdf", t + "_key.txt") if f in fs), None)
        out.append({"名": t, "卷": f"{s}/卷/{t}.pdf", "答": f"{s}/卷/{ans}" if ans else None,
                    "母": f"{s}/卷/{t}_filled.json" if t + "_filled.json" in fs else None,
                    "文": f"{s}/卷/{t}.txt" if t + ".txt" in fs else None})
    return out

PAGE_CSS = """body{font-family:"Noto Sans TC","PingFang TC",system-ui,sans-serif;margin:0;background:#fafafa;color:#1a1a1a;line-height:1.7}
main{max-width:760px;margin:0 auto;padding:18px 14px 48px}h1{font-size:1.3rem;margin:4px 0}h2{font-size:1.05rem;margin:22px 0 6px}
.hint{background:#fff8e1;border:1px solid #f0d58a;border-radius:8px;padding:8px 10px;font-size:.92rem}
.para{background:#fff;border:1px solid #e4e4e4;border-radius:10px;padding:12px 14px;margin:10px 0}
.code{white-space:pre-wrap;font:13px/1.6 ui-monospace,"Noto Sans Mono CJK TC",monospace;background:#f3f3f3;padding:12px;border-radius:8px}
a{color:#1a1a1a}.muted{color:#666;font-size:.85rem}"""

def verified(s, t):
    """Claude 解過一次才算驗證：packs/<科>/卷/<卷名>_解.json（{"日期", "解者", "結論"}）。沒有就是形式上的。"""
    f = os.path.join(P, s, "卷", t + "_解.json")
    try: return json.load(open(f)) if os.path.exists(f) else None
    except Exception: return None

def status(s, t):
    v = verified(s, t)
    return (f'已驗證｜{v.get("解者", "Claude")} {v.get("日期", "")} 解過一次：{v.get("結論", "")}' if v else
            "形式上｜題目依機制自動掛到各站，還沒解過；等 Claude 解一次，才知道每站是不是真的派得上用場")

def item_scenes(s, t):
    """逐題最小場景，取自填好的 JSON 的「場景」。"""
    f = os.path.join(P, s, "卷", t + "_filled.json")
    if not os.path.exists(f): return []
    d = json.load(open(f)); out = []
    for x in d.get("items", []) + d.get("calc", []) + d.get("nonchoice", []):
        if x.get("場景"): out.append((f"Q{x['n']:02d}" if isinstance(x["n"], int) else str(x["n"]), x["場景"]))
    return out

def at_log(s):
    """各站的 @ 紀錄：人呼叫幾次、AI樣本幾次、忘了幾次。連續三次段考都沒有人 @ 的站，代表觸發不像現實，或沒人願意 @。"""
    rs = [r for r in SMP if r.get("科") == s]
    if not rs: return '<p class="muted">@ 紀錄：還沒有。真實遇到某一站（或事後想起來）就記一筆；沒人 @ 時由 AI 依你的生活經驗當樣本跑一次。</p>'
    cnt = {}
    for r in rs:
        c = cnt.setdefault(r["站"], {"人": 0, "AI樣本": 0, "忘了": 0})
        c["忘了" if r.get("結果") == "忘了 @" else r.get("呼叫者", "人")] += 1
    return '<p class="muted">@ 紀錄：' + "；".join(f'{k}　人 {v["人"]}・AI樣本 {v["AI樣本"]}・忘了 {v["忘了"]}' for k, v in cnt.items()) + "</p>"

def paper_page(s, k, p):
    from scene_fmt import scene_for_paper, scene_code
    sp = scene_for_paper(k["最小場景"], R, s, p["名"]) if isinstance(k.get("最小場景"), dict) else None
    fx = os.path.join(P, s, "卷", p["名"] + "_修飾現實.txt")
    paras = open(fx).read().strip().split("\n", 1)[1].strip().split("\n\n") if os.path.exists(fx) else []
    two = "".join(f'<div class="para">{E(x)}</div>' for x in paras) or '<p class="muted">兩段待寫：作答的人挑一個程式預測的錯配，先寫正解的增益，再寫錯配的後果。</p>'
    body = (f'<h1>{E(p["名"])}｜考卷修飾現實</h1><p class="hint">{E(status(s, p["名"]))}</p>'
            f'<p class="hint">這一頁回答一件事：<b>這張卷在現實裡改變了什麼</b>。上面兩段挑一個程式預測的錯配，對照正解帶來的增益與錯配造成的後果；下面是這張卷全部的 @ 理想化互動，普通人只靠常識，訓練有素的人刷過題、會問 AI。</p>'
            f'<h2>一、正解的增益與錯配的後果</h2>{two}'
            f'<h2>二、這張卷全部的理想化互動</h2>' + (f'<pre class="code">{E(scene_code(sp))}</pre>' if sp else '<p class="muted">這張卷還沒有最小場景。</p>') +
            f'<p class="muted"><a href="../../index.html">回水龍頭</a>｜<a href="{U(p["名"] + ".pdf")}">考卷 PDF</a></p>')
    open(os.path.join(P, s, "卷", p["名"] + "_修飾現實.html"), "w").write(
        f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(p["名"])}｜考卷修飾現實</title><style>{PAGE_CSS}</style></head><body><main>{body}</main></body></html>')

def row(p, first, s=None, k=None):
    dl = lambda path, label: f'<a class="btn dl" href="{U(path)}" download="{E(os.path.basename(path))}">下載{label}</a>'
    links = [f'<a class="btn{" main" if first else ""}" href="{U(p["卷"])}">考卷 PDF</a>', dl(p["卷"], "考卷")]
    if p["答"]: links += [f'<a class="btn" href="{U(p["答"])}">答案</a>', dl(p["答"], "答案")]
    if p["文"]: links.append(f'<a class="btn" href="{U(p["文"])}">純文字</a>')
    if p["母"]: links.append(f'<a class="btn" href="{U(p["母"])}">填好的母版</a>')
    extra = ""
    if s and isinstance((k or {}).get("最小場景"), dict):
        from scene_fmt import scene_for_paper, scene_code
        sp = scene_for_paper(k["最小場景"], R, s, p["名"])
        v = verified(s, p["名"])
        if sp:
            extra += (f'<details><summary>最小場景（理想化互動）｜這張卷｜{len(sp["站"])} 個 @ 模組｜{"已驗證" if v else "形式上，待 Claude 解一次"}</summary>'
                      f'<p class="muted">{E(status(s, p["名"]))}</p>'
                      f'<pre class="code">{E(scene_code(sp))}</pre><p class="muted">{E(sp["結果"])}</p>{at_log(s)}</details>')
        isc = item_scenes(s, p["名"])
        if isc:
            extra += (f'<details><summary>逐題最小場景｜{len(isc)} 題</summary>'
                      f'<pre class="code">{E(chr(10).join(f"{q}　{t}" for q, t in isc))}</pre></details>')
        paper_page(s, k, p)
        done = os.path.exists(os.path.join(P, s, "卷", p["名"] + "_修飾現實.txt"))
        extra += f'<div class="ls"><a class="btn" href="{U(s + "/卷/" + p["名"] + "_修飾現實.html")}">考卷修飾現實（這張卷{"" if done else "，兩段待寫"}）</a></div>'
    return f'<li><div class="nm">{E(p["名"])} <span class="muted">{E(tag(p["名"]))}</span></div><div class="ls">{"".join(links)}</div>{extra}</li>'

def scene(sc):
    if not isinstance(sc, dict): return '<p class="muted">最小場景：待填</p>'
    from scene_fmt import scene_code
    return (f'<details><summary>最小場景｜{len(sc["站"])} 個 @ 模組</summary>'
            f'<pre class="code">{E(scene_code(sc))}</pre><p class="muted">{E(sc["結果"])}</p></details>')

top = ""
try:
    from master_call import build
    _M, _code, _miss, _orph = build()
    from master_call import story, latest, TAG
    _st, _stale = story([latest(x)[0] for x in TAG if latest(x)[0]])
    def _md(t):   # 敘事 md 轉成簡單 HTML：## 標題、### 小標、- 條列、段落
        out = []
        for blk in t.split("\n\n"):
            b = blk.strip()
            if not b: continue
            if b.startswith("# "): continue
            if b.startswith("### "): out.append(f'<h4 style="margin:12px 0 4px">{E(b[4:])}</h4>')
            elif b.startswith("## "): out.append(f'<h3 style="margin:16px 0 6px">{E(b[3:])}</h3>')
            elif b.startswith("- "): out.append("<ul style='list-style:disc;padding-left:20px'>" + "".join(f"<li style='border:0;padding:2px 0'>{E(x[2:])}</li>" for x in b.splitlines()) + "</ul>")
            else: out.append(f"<p style='margin:6px 0'>{E(b)}</p>")
        return "".join(out)
    story_html = (f'<details open><summary>敘事版：某人手持三張卷的一天</summary>{_md(_st)}</details>' if _st else "") + (f'<p class="hint">⚠ {E(_stale)}</p>' if _stale else "")
    top = (f'<section><h2>總呼叫</h2><p class="muted">三科最新一卷排進同一個早上的 @ 決策點；各科最小場景是掛在這些 @ 底下的子模組。{E(_M["偏序"]["說明"])}。</p>'
           + story_html +
           f'<details><summary>程式碼版：@ 決策點與模組</summary><pre class="code">{E(_code)}</pre></details>'
           f'<p class="tp"><a class="btn main" href="總呼叫.txt">純文字版（給 AI 讀）</a> <a class="btn" href="總呼叫.md">說明</a></p>'
           f'<p class="muted">分對話展開，一個對話只展開一個 @：{E(_M["開場句"].replace("{@}", "@停車"))}</p></section>')
except Exception as ex:
    top = f'<p class="muted">總呼叫暫時排不出來：{E(str(ex))}</p>'
cards = []
for s in ORDER + sorted(set(os.listdir(P)) - set(ORDER)):
    if not os.path.isdir(os.path.join(P, s)): continue
    pj = os.path.join(P, s, "pack.json"); k = json.load(open(pj)) if os.path.exists(pj) else {}
    ps = papers(s)
    if not ps and not k: continue
    head = f'<h2>{E(NAME.get(s, s))}</h2><p class="hint">做題前，先展開那張卷下方的「最小場景」讀一遍。</p><p class="muted">{E(k.get("名", ""))}{"｜" + E(k["狀態"]) if k.get("狀態") else ""}</p>'
    lst = "".join(row(p, i == 0, s, k) for i, p in enumerate(ps[:3]))
    more = "".join(row(p, False, s, k) for p in ps[3:])
    more = f'<details><summary>更早的卷（{len(ps) - 3}）</summary><ul>{more}</ul></details>' if more else ""
    tpl = "".join(f'<a class="btn" href="{U("../" + m["檔"])}" download>{E(m["id"])}</a>' for m in k.get("母版", []))
    tpl = f'<p class="tp">母版：{tpl}</p>' if tpl else ""
    if k.get("回跑包頁"): tpl += f'<p class="tp">回跑包（點開作答）：<a class="btn main" href="{E(k["回跑包頁"])}">打開回跑包</a>' + (f' <a class="btn dl" href="{U(s + "/" + os.path.basename(k["QR封面"]))}" download>QR 封面</a>' if k.get("QR封面") else "") + '</p>'
    if os.path.exists(os.path.join(P, s, "前卷差距.md")): tpl += f'<p class="tp">出下一張卷前先讀：<a class="btn" href="{U(s + "/前卷差距.md")}">前卷差距</a></p>'
    attachments = "".join(
        f'<p class="tp"><a class="btn" href="{U(s + "/" + paper["檔"])}">{E(paper["名"])} PDF</a></p>'
        for paper in k.get("附卷", [])
    )
    cards.append(f'<section id="{E(s)}">{head}{attachments}<ul>{lst or "<li class=muted>還沒有卷</li>"}</ul>{more}{tpl}'
                 f'<p class="muted"><a href="{U(s + "/README.md")}">這一包的說明</a></p></section>')

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
page = f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>回跑包水龍頭</title>
<style>
body{{font-family:"Noto Sans TC","PingFang TC",system-ui,sans-serif;margin:0;background:#fafafa;color:#1a1a1a;line-height:1.55}}
main{{max-width:760px;margin:0 auto;padding:18px 14px 48px}}
h1{{font-size:1.45rem;margin:4px 0}} h2{{font-size:1.15rem;margin:0}}
section{{background:#fff;border:1px solid #e4e4e4;border-radius:12px;padding:14px;margin:14px 0}}
ul{{list-style:none;padding:0;margin:10px 0}} li{{padding:8px 0;border-top:1px solid #f0f0f0}} li:first-child{{border-top:0}}
.nm{{font-size:.92rem;font-weight:600;word-break:break-all}} .ls{{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}}
.btn{{display:inline-block;padding:7px 12px;border:1px solid #cfcfcf;border-radius:8px;text-decoration:none;color:#1a1a1a;font-size:.9rem;background:#fff}}
.btn.main{{background:#1a1a1a;color:#fff;border-color:#1a1a1a}}
.btn.dl{{border-style:dashed}}
.hint{{background:#fff8e1;border:1px solid #f0d58a;border-radius:8px;padding:8px 10px;font-size:.92rem;margin:8px 0}}
.muted{{color:#666;font-size:.85rem;margin:4px 0}} .tp{{font-size:.88rem;margin:8px 0}} .tp .btn{{padding:4px 9px;margin-left:4px}}
details{{margin-top:8px}} summary{{cursor:pointer;font-size:.9rem}}
.code{{white-space:pre-wrap;overflow-x:auto;font:12.5px/1.55 ui-monospace,"Noto Sans Mono CJK TC",monospace;background:#f6f6f6;padding:10px;border-radius:8px}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;font-size:.8rem;margin:6px 0}} td,th{{border:1px solid #e4e4e4;padding:4px 6px;vertical-align:top;text-align:left}}
</style></head><body><main>
<h1>回跑包水龍頭</h1>
<p class="hint"><b>做題前，先展開並閱讀最小場景</b>：先讀最上面的總呼叫，再展開那張卷下方的「最小場景」，知道每一題在現實裡由哪個 @ 呼叫，再開始作答。</p>
<p class="muted">打開就能拿卷：每一科最上面那張是最新的；虛線按鈕直接下載。ChatGPT 交資料、Claude 驗收排版之後，這頁每小時自動更新。最後更新：{now}（台北）</p>
{top}{"".join(cards)}
<p class="muted"><a href="../index.html">出題總則</a>｜<a href="../改版紀錄.md">改版紀錄</a>｜<a href="https://github.com/PETROCK4399/claude-rerun-pack">GitHub</a></p>
</main></body></html>
'''
open(os.path.join(P, "index.html"), "w").write(page)
json.dump(REG, open(REG_P, "w"), ensure_ascii=False, indent=1); print("寫入 packs/index.html，", len(cards), "科")
