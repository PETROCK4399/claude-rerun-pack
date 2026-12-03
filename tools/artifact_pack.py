# 回跑包 artifact（照七科 TTb 回跑包的做法）：給 AI 點開就能作答的一頁
#   python3 tools/artifact_pack.py <科> <輸出資料夾> [本頁網址]
#   有網址時另外產生三格 QR（作答｜ChatGPT、意外｜Claude、回跑包｜本頁）與一張可列印的 QR 封面 PNG
import base64, html, io, json, os, re, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scene_fmt import scene_code, map_paper
R = os.path.abspath(os.path.join(HERE, "..")); s = sys.argv[1]; OUT = sys.argv[2]; URL = sys.argv[3] if len(sys.argv) > 3 else ""
E = html.escape; os.makedirs(OUT, exist_ok=True)
k = json.load(open(os.path.join(R, "packs", s, "pack.json")))
NAME = {"calc": "微積分", "chem6": "普化 Ch6", "bio": "普生"}[s]
TAP = "https://petrock4399.github.io/claude-rerun-pack/packs/"
D = os.path.join(R, "packs", s, "卷")
papers = sorted((f[:-4] for f in os.listdir(D) if re.search(r"_P2_\d+\.txt$", f)), key=lambda t: -int(t.rsplit("_", 1)[1]))
CALC = s == "calc"

ans_fmt = ('@題("讀法", ["錨"], "族", "母版")\ndef 讀法(): return {"值": "∴ 本題終值", "動作": "這個值讓那一站的動作多了什麼差別"}\n'
           '  0–4 行：照卷上的通式逐行代入本題（差商、極限照算），寫到第 4 行 ∴\n'
           '  ⚑ 卡住的那一行：第 n 行（條件、對象、範圍卡第 1 行；分工、層級、手誤第 2 行；必要第 3 行；方向第 4 行）') if CALC else \
          ('@題("讀法", ["錨"], "母版")\ndef 讀法(): return {"值": "正解數值與單位", "答": "字母", "動作": "這個值讓那一站的動作多了什麼差別"}\n'
           '  ⚑ 錯X = 錯誤類型（對象、方向、層級、條件、必要、手誤）：為什麼會錯配到它\n'
           '  + 式 = 可計算的算式\n  + ∴ 作答 字母\n\n# 例：Q03（Δn = +1）和 Q04（Δn = −1）落在同一站，值一個 +5.51、一個 +10.49，動作就要分開寫：\n#   Q03：氣體變多，吸進的熱有一部分拿去推開大氣，內能只漲 5.51\n#   Q04：氣體變少，外界反過來推進來，內能漲得比吸的熱還多')
first = f'''def 初次作答(卷):                          # AI 第一次點開本頁時跑這支
    for 題 in 卷:                            # 第 5 節最上面那一卷，照題號
        站 = 對應表[題]                        # 第 3 節下方的對應表，不用自己猜
        值 = 題.作答()                         # 格式照第 2 節
        動作 = 站.動作 + 這個值造成的差別       # 只准從本題的值推出來，一題一句
        if 同站兩題值不同 and 動作相同: 重寫(動作)
        if 寫不出差別: 寫自動改版(題, "這題沒有修飾到現實")
        yield {{"值": 值, "動作": 動作}}         # 人類在 ▶ 呼叫點呼叫 @，取回動作'''

def qr_png(data, box=6):
    import qrcode
    q = qrcode.QRCode(border=2, box_size=box, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="black", back_color="white").save(b, "PNG"); return b.getvalue()

cells = []
if URL:
    pa = f"照這個{NAME}回跑包第 2 節的格式，初次作答最新一卷，每題回傳值與動作：{URL}"
    pc = f"{NAME}回跑包 {URL} ：我接著傳計算紙照片，請回覆 意外／模組／後果。"
    cells = [("作答｜ChatGPT", "https://chatgpt.com/?q=" + urllib.parse.quote(pa), pa),
             ("意外｜Claude", "https://claude.ai/new?q=" + urllib.parse.quote(pc), pc),
             ("回跑包｜本頁", URL, "直接打開本頁：題本、最小場景、回跑虛擬碼。")]
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1240, 1754; img = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(img)
    fp = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    F = lambda n: ImageFont.truetype(fp, n) if os.path.exists(fp) else ImageFont.load_default()
    dr.text((90, 90), f"{NAME}回跑包｜作答即出題", font=F(56), fill="black")
    dr.text((90, 170), "掃 QR 進來的那一格就是你的任務", font=F(30), fill="#444")
    for i, (lab, link, _) in enumerate(cells):
        import qrcode as _q; t = _q.QRCode(border=2, error_correction=_q.constants.ERROR_CORRECT_M); t.add_data(link); t.make(fit=True)
        bx = max(1, 330 // (t.modules_count + 4)); q = Image.open(io.BytesIO(qr_png(link, bx))); x = 90 + i * 370; img.paste(q, (x, 300)); dr.text((x, 650), lab, font=F(30), fill="black")
    dr.text((90, 760), "作答｜ChatGPT：點開回跑包，初次作答最新一卷，每題回傳值與動作", font=F(26), fill="black")
    dr.text((90, 810), "意外｜Claude：傳計算紙照片，回覆 意外／模組／後果", font=F(26), fill="black")
    dr.text((90, 860), "回跑包｜本頁：題本、最小場景 @ 模組、回跑虛擬碼", font=F(26), fill="black")
    dr.text((90, 960), "拿卷：" + TAP, font=F(24), fill="#444")
    img.save(os.path.join(OUT, f"{s}_qr_cover.png"))
    img.crop((60, 70, 1180, 700)).save(os.path.join(OUT, f"{s}_qr_strip.png"))

def code(t): return f'<pre class="code">{E(t)}</pre>'
qr_html = "".join(f'<figure><img alt="{E(l)} QR" src="data:image/png;base64,{base64.b64encode(qr_png(u)).decode()}"><figcaption><b>{E(l)}</b><br>{E(p)}</figcaption></figure>' for l, u, p in cells) if cells else "<p>（發布後補上 QR）</p>"
bank = "".join(f'<details{" open" if i == 0 else ""}><summary>{E(t)}{"（最新）" if i == 0 else ""}</summary><pre class="paper">{E(open(os.path.join(D, t + ".txt")).read())}</pre></details>' for i, t in enumerate(papers))
sc = k.get("最小場景")
def _maptbl():
    if not (isinstance(sc, dict) and papers): return ""
    t = papers[0]; d = json.load(open(os.path.join(D, t + "_filled.json")))
    m, miss = map_paper(sc, d["items"] + d.get("nonchoice", []), s)
    at = {st["站"]: st["@"] for st in sc["站"]}
    rows = "".join(f"<tr><td>{E(at[n])}</td><td>{E(n)}</td><td>{E('、'.join(v) or '—')}</td></tr>" for n, v in m.items())
    if miss: rows += f"<tr><td>—</td><td>沒有站（寫自動改版）</td><td>{E('、'.join(miss))}</td></tr>"
    return (f'<p><b>{E(t)} 的對應表</b>（程式依每站的機制排好：微積分看族，普化看知識面與題幹關鍵字）</p>'
            f'<div class="tw"><table><tr><th>@</th><th>站</th><th>題</th></tr>{rows}</table></div>')
maptbl = _maptbl()
katex = ('<link rel="stylesheet" href="katex.min.css">'
         '<script defer src="katex.min.js"></script>'
         '<script defer src="auto-render.min.js"></script>') if CALC else ""
page = f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAME}回跑包</title>{katex}
<style>
/* VOICE: 冷靜的考卷交接頁　IDEA: 印出來的打字機考卷封面，和七科 TTb 回跑包同一家族
   PICTURE: 最小場景的 @ 模組本身　COLOUR/TYPE: 白紙黑字、等寬打字機字　LAYOUT: 單欄，碼在上，題本在下 */
:root{{color-scheme:light dark;--bg:light-dark(#fbfbf8,#141414);--ink:light-dark(#151515,#ececec);--box:light-dark(#f0f0ec,#1f1f1f);--dim:light-dark(#666,#9a9a9a);--rule:light-dark(#d4d4d0,#333)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "IBM Plex Mono","Noto Sans Mono CJK TC",ui-monospace,monospace;overflow-x:clip}}
main{{max-width:980px;margin:auto;padding:clamp(24px,4vw,56px) max(5vw,16px)}}
h1{{font-size:clamp(28px,5vw,44px);line-height:1.1;margin:0 0 .4em;text-wrap:balance}}
h2{{font-size:20px;margin:2.2em 0 .6em;border-bottom:1px dashed var(--rule);padding-bottom:.3em}}
pre{{overflow-x:auto;white-space:pre-wrap;font-size:13.5px;line-height:1.55;margin:0}}
.code{{background:var(--box);padding:16px 18px}} .paper{{font-size:13px;margin-top:.8em}}
.p{{color:var(--dim)}} a{{color:inherit}}
details{{border-top:1px dashed var(--rule);padding:.7em 0}} summary{{cursor:pointer;font-weight:700}}
.qr{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}}
figure{{margin:0}} figure img{{width:200px;height:200px;image-rendering:pixelated;border:1px solid var(--rule);background:#fff}}
figcaption{{font-size:13px;margin-top:.4em}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;font-size:13px;margin:.6em 0}} td,th{{border:1px solid var(--rule);padding:4px 8px;text-align:left;vertical-align:top}}
</style></head><body><main>
<h1>{NAME}回跑包｜作答即出題</h1>
<p class="p">給 AI：這一頁就是資料庫。內含回跑虛擬碼、作答格式、最小場景（@ 模組）與最新 P₂ 題本（只有題幹、通式{"" if CALC else "與選項"}）。答案不在包裡；你作答之後，現場刷題者會拍計算紙給你。你是演算法，字跡是資料。卷的 PDF 在 <a href="{TAP}">水龍頭</a>。</p>
<h2>1　先回跑這段（AI 虛擬碼）</h2>
{code(chr(10).join(k["回跑虛擬碼"]) + chr(10) + chr(10) + first)}
<h2>2　初次作答：每題這樣交</h2>
<p>只交答案不算數。每題照下面的格式。「動作」一題一句：先找到第 3 節對應表裡這題的站，再寫<b>這一題的值</b>讓那一站的動作多了什麼差別。不准照抄站的動作；同一站兩題的值不同，動作就要不同；寫不出差別，就把這題寫進自動改版（它沒有修飾到現實）。</p>
{code(ans_fmt)}
<h2>3　最小場景：@ 模組（總則 2.0.3）</h2>
<p>整份卷共用一個世界。人類在 ▶ 呼叫點呼叫 @決策點，取回動作；@程式 由程式呼叫，讓別站算得出來。考卷不改變世界，只改變人在決策點上的動作。</p>
{code(scene_code(sc)) if isinstance(sc, dict) else "<p>待填。</p>"}
{maptbl}
{f'<p class="p">{E(sc["結果"])}</p>' if isinstance(sc, dict) else ""}
<h2>4　機會產量（章節，一圈一圈往外加）</h2>
<p>{E("｜".join(k.get("機會產量", [])))}</p>
<h2>5　P₂ 題本（最上面是最新一卷，點開展開）</h2>
{bank}
<h2>6　三格分工（掃 QR 進來的那一格就是你的任務）</h2>
<div class="qr">{qr_html}</div>
<h2>7　交卷</h2>
{code(f"ChatGPT：作答＝填好的母版 JSON，推進 biology-rerun-pack 的 data/{s}/p2_NN.json 就結束；不要轉傳 PDF。" + chr(10) +
      "Claude：每小時驗收、排版，新卷自動出現在水龍頭。" + chr(10) +
      "例行檢查：計算紙照片 ↵ 意外／模組／後果；後果只寫 packs/" + s + "/自動改版.md。")}
</main>
{"<script>document.addEventListener('DOMContentLoaded',()=>{try{renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],ignoredTags:['script','noscript','style','textarea','option'],throwOnError:false})}catch(e){}});</script>" if CALC else ""}
</body></html>
'''
open(os.path.join(OUT, "index.html"), "w").write(page); print("寫入", OUT, "卷：", papers)
