# 驗收 ChatGPT 的微積分 P₂ 卷：data/calc/p2_NN.json。只讀資料；報告寫 reports/data_calc.md，PDF 只寫 subjects/calc/p2/
# 用法：python3 validate_calc.py 資料倉庫的data/ 本倉庫根目錄 [--render]
import json, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import p2calc
SRC, ROOT = sys.argv[1], sys.argv[2]; RENDER = "--render" in sys.argv
D, OUT, REP = os.path.join(SRC, "calc"), os.path.join(ROOT, "subjects", "calc", "p2"), os.path.join(ROOT, "reports")
TT = "F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13".split()
SRCN = {"PR": 7, "TT": 7, "TSn": 6}           # P₁、TT、TSn 輪流供題 7／7／6
os.makedirs(REP, exist_ok=True); os.makedirs(OUT, exist_ok=True)

def check(p):
    err = []
    it, cc = p.get("items", []), p.get("calc", [])
    if len(it) != 20: err.append(f"非選要 20 題，現在 {len(it)} 題")
    if [x.get("n") for x in it] != list(range(1, len(it) + 1)): err.append("題號要是 1–20 依序")
    if [x.get("族") for x in it] != TT[:len(it)]: err.append("第 n 格的族 ≠ TT 第 n 題的族（F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13）")
    if [x.get("n") for x in cc] != ["計一", "計二"]: err.append("計算題要剛好兩題：計一、計二")
    cnt = {k: sum(1 for x in it if re.match(k + r"\d", str(x.get("母", "")))) for k in SRCN}
    if cnt != SRCN: err.append(f"供題比例要 P₁ 7／TT 7／TSn 6（母 欄位寫 PR01、TT02、TSn08…），現在 {cnt}")
    for x in it + cc:
        k = f"{x.get('n')}"; e = []
        for f in ("族", "母", "讀", "錨", "題", "式", "答"):
            if f not in x: e.append(f"缺 {f}")
        if "選" in x: e.append("微積分不出選擇題：拿掉 選")
        if x.get("讀") and not re.search(r"[？?]|幾|多少|什麼|哪", x["讀"]): e.append("讀法不是問句")
        an = x.get("錨", [])
        if not 1 <= len(an) <= 2: e.append(f"錨點 {len(an)} 個（要 1–2 個）")
        for a in an:
            if a not in x.get("題", ""): e.append(f"錨點「{a}」不在題幹裡")
        fs = x.get("式", [])
        if len(fs) != 5: e.append(f"式要 0–4 共 5 行，現在 {len(fs)} 行")
        elif not fs[4].startswith("∴"): e.append("第 4 行要以 ∴ 開頭")
        if x.get("題", "").count("$") % 2 or any(f.count("$") % 2 for f in fs): e.append("$ 沒有成對")
        if e: err.append(f"{k}：" + "；".join(e))
    if not err:
        _, bad = p2calc.prepare(json.loads(json.dumps(p)))
        err += bad
    return err

L = ["# 資料驗收｜微積分 P₂（data/calc/p2_NN.json）", ""]
bad_total = 0; todo = []
files = sorted(f for f in os.listdir(D) if re.fullmatch(r"p2_\d{2}\.json", f)) if os.path.isdir(D) else []
if not files: L.append("還沒有卷：等 ChatGPT 放 data/calc/p2_01.json")
for f in files:
    raw = open(os.path.join(D, f), "rb").read(); h = hashlib.sha256(raw).hexdigest()[:16]
    try: p = json.loads(raw); err = check(p)
    except Exception as ex: err = [f"JSON 讀不了：{ex}"]
    stem = "calc_" + f[:-5].upper().replace("P2_", "P2_")
    if err:
        bad_total += 1; L.append(f"- ✗ {f}"); L += [f"  - {x}" for x in err]; continue
    shaf = os.path.join(OUT, stem + ".sha")
    same = os.path.exists(shaf) and open(shaf).read().strip() == h and os.path.exists(os.path.join(OUT, stem + ".pdf"))
    if same: L.append(f"- ✓ {f}　已印：subjects/calc/p2/{stem}.pdf"); continue
    todo.append((f, p, stem, h))
    if not RENDER: L.append(f"- ✓ {f}　通過，等待排版")
for f, p, stem, h in (todo if RENDER else []):
    pages = p2calc.render(p, OUT, stem)
    open(os.path.join(OUT, stem + ".sha"), "w").write(h + "\n")
    L.append(f"- ✓ {f}　已印：subjects/calc/p2/{stem}.pdf（{pages} 頁{'' if pages % 2 == 0 else '，⚠ 奇數頁'}）")
L += ["", "全部通過" if not bad_total else f"{bad_total} 張卷要修"]
open(os.path.join(REP, "data_calc.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
if not RENDER: print(f"TODO={len(todo)}")
sys.exit(1 if bad_total else 0)
