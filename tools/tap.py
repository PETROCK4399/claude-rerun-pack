# 水龍頭：重寫 packs/index.html —— 打開就能拿卷，不用進倉庫的資料夾撈
# 每次驗收（ingest）排完新卷後重跑；GitHub Pages 網址：https://petrock4399.github.io/claude-rerun-pack/packs/
import datetime, html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); P = os.path.join(R, "packs")
E = html.escape; U = lambda p: urllib.parse.quote(p)
NAME = {"bio": "普生", "chem6": "普化 Ch6", "calc": "微積分"}
ORDER = ["bio", "chem6", "calc"]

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
        if sp:
            extra += (f'<details><summary>最小場景（理想化互動）｜這張卷｜{len(sp["站"])} 個 @ 模組</summary>'
                      f'<pre class="code">{E(scene_code(sp))}</pre><p class="muted">{E(sp["結果"])}</p></details>')
        fx = os.path.join(P, s, "卷", p["名"] + "_修飾現實.txt")
        extra += (f'<div class="ls"><a class="btn" href="{U(s + "/卷/" + p["名"] + "_修飾現實.txt")}">考卷修飾現實（這張卷）</a></div>' if os.path.exists(fx)
                  else '<p class="muted">考卷修飾現實（這張卷）：待寫</p>')
    return f'<li><div class="nm">{E(p["名"])}</div><div class="ls">{"".join(links)}</div>{extra}</li>'

def scene(sc):
    if not isinstance(sc, dict): return '<p class="muted">最小場景：待填</p>'
    from scene_fmt import scene_code
    return (f'<details><summary>最小場景｜{len(sc["站"])} 個 @ 模組</summary>'
            f'<pre class="code">{E(scene_code(sc))}</pre><p class="muted">{E(sc["結果"])}</p></details>')

top = ""
try:
    from master_call import build
    _M, _code, _miss, _orph = build()
    top = (f'<section><h2>總呼叫</h2><p class="muted">三科最新一卷排進同一個早上的 @ 決策點；各科最小場景是掛在這些 @ 底下的子模組。{E(_M["偏序"]["說明"])}。</p>'
           f'<details open><summary>@ 決策點與模組</summary><pre class="code">{E(_code)}</pre></details>'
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
    cards.append(f'<section>{head}<ul>{lst or "<li class=muted>還沒有卷</li>"}</ul>{more}{tpl}'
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
open(os.path.join(P, "index.html"), "w").write(page); print("寫入 packs/index.html，", len(cards), "科")
