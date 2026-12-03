# 驗收 ChatGPT 的微積分 P₂ 卷：data/calc/p2_NN.json。只讀資料；報告寫 reports/data_calc.md，PDF 只寫 subjects/calc/p2/
# 用法：python3 validate_calc.py 資料倉庫的data/ 本倉庫根目錄 [--render]
import json, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import p2calc, calcdata
sys.path.insert(0, os.path.dirname(HERE)); import p2layout as PL
FULL = {"P1": calcdata.P1, "TT": calcdata.TT, "TSn": calcdata.TS}   # 全卷：一份母版全部題號各出一題
PFX = {"P1": ("PR",), "TT": ("TTa", "TT"), "TSn": ("TSn", "TS")}
SRC, ROOT = sys.argv[1], sys.argv[2]; RENDER = "--render" in sys.argv
D, OUT, REP = os.path.join(SRC, "calc"), os.path.join(ROOT, "packs", "calc", "卷"), os.path.join(ROOT, "reports")
TT = "F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13".split()
SRCN = {"PR": 7, "TT": 7, "TSn": 6}           # P₁、TT、TSn 輪流供題 7／7／6
os.makedirs(REP, exist_ok=True); os.makedirs(OUT, exist_ok=True)

def item_rules(x):
    k = f"{x.get('n')}"; e = []
    for f in ("母", "讀", "錨", "題", "式", "答"):
        if f not in x: e.append(f"缺 {f}")
    if "選" in x: e.append("微積分不出選擇題：拿掉 選")
    if x.get("讀"): e += PL.ask_rules(x["讀"])
    an = x.get("錨", [])
    e += PL.core_rules(x, an)
    if not 1 <= len(an) <= 2: e.append(f"錨點 {len(an)} 個（要 1–2 個）")
    for a in an:
        if a not in x.get("題", ""): e.append(f"錨點「{a}」不在題幹裡")
    fs = x.get("式", [])
    if len(fs) != 5: e.append(f"式要 0–4 共 5 行，現在 {len(fs)} 行")
    elif not fs[4].startswith("∴"): e.append("第 4 行要以 ∴ 開頭")
    if x.get("題", "").count("$") % 2 or any(f.count("$") % 2 for f in fs): e.append("$ 沒有成對")
    return [f"{k}：" + "；".join(e)] if e else []

def check_full(p):  # 全卷三條：區照母版、zip、圖
    T = FULL.get(p.get("全卷")); err = []
    if not T: return [f"全卷 要寫 P1／TT／TSn，現在是 {p.get('全卷')}"]
    if "全卷" not in p.get("title", ""): err.append("title 要寫出「全卷」，例如「微積分 P₁ 全卷」")
    items = p.get("items", []); byn = {x.get("n"): x for x in items}
    need = [q["n"] for q in T["items"]]
    if sorted(map(str, byn)) != sorted(map(str, need)) or len(items) != len(need): err.append(f"題號要剛好是母版的 {len(need)} 題：{need}")
    fam = {q["n"]: q["族"] for q in T["items"]}
    for x in items:
        n = x.get("n"); m = str(x.get("母", ""))
        if not any(m == f"{pf}{n:02d}" if isinstance(n, int) else m == f"{pf}{n}" for pf in PFX[p["全卷"]]): err.append(f"{n}：母 要寫成 {PFX[p['全卷']][0]}{n:02d}" if isinstance(n, int) else f"{n}：母 要寫成 {PFX[p['全卷']][0]}{n}")
        if x.get("族", fam.get(n)) != fam.get(n): err.append(f"{n}：族 要跟母版一樣（{fam.get(n)}）")
        x.setdefault("族", fam.get(n, "F1"))
        err += item_rules(x)
    zs = p.get("zones", [])
    if [z.get("id") for z in zs] != [z["id"] for z in T["zones"]]: err.append("區號要照母版：" + "、".join(z["id"] for z in T["zones"]))
    for z, tz in zip(zs, T["zones"]):
        qs = z.get("qs", [])
        if sorted(map(str, qs)) != sorted(map(str, tz["ids"])): err.append(f"區 {tz['id']} 的題號要是 {tz['ids']}")
        zp = [tuple(x[:2]) for x in z.get("zip", [])]
        if len(qs) >= 2 and not zp: err.append(f"區 {tz['id']}：兩題以上的區至少一組 zip" + (f"（母版配的是 {tz['zip'][0][0]}／{tz['zip'][0][1]}）" if tz["zip"] else ""))
        used = [n for pr in zp for n in pr]
        if len(used) != len(set(used)): err.append(f"區 {tz['id']}：一題只能進一組 zip")
        for a, b in zp:
            if a not in qs or b not in qs: err.append(f"區 {tz['id']}：zip {a}／{b} 要在本區內"); continue
            A, B = byn.get(a, {}), byn.get(b, {})
            if A.get("讀") != B.get("讀"): err.append(f"zip {a}／{b}：讀法要相同（同機制）")
            if A.get("錨") == B.get("錨"): err.append(f"zip {a}／{b}：錨點要不同（換一個變數）")
        if tz["圖"]:
            g = z.get("圖")
            if not g or not g.get("y") or not g.get("x"): err.append(f"區 {tz['id']}：母版有圖，要給 圖 = {{y: 縱軸原字, x: [橫軸標點]}}（母版：{tz['圖'][0]}｜{'、'.join(tz['圖'][1])}）")
            elif not any("如圖" in byn.get(q, {}).get("題", "") for q in qs): err.append(f"區 {tz['id']}：至少一題寫「如圖」從圖出")
    if not err:
        _, bad = p2calc.prepare(json.loads(json.dumps(p)))
        err += bad
    return err

def zone_rules(p, it):  # 總則 2.0：每張 P₂ 都要有區、zip、圖
    zs = p.get("zones", []); byn = {x.get("n"): x for x in it}; e = []
    if not zs or not all(isinstance(z, dict) for z in zs):
        return ['zones 要寫成 {"id", "名", "qs", "zip", "圖"}（總則 2.0：每張 P₂ 都要有區、zip、圖）']
    if sorted(q for z in zs for q in z.get("qs", [])) != sorted(byn): e.append("zones 的 qs 要剛好涵蓋 1–20 各一次")
    figs = 0
    for z in zs:
        qs = z.get("qs", []); zp = [tuple(x[:2]) for x in z.get("zip", [])]
        if len(qs) >= 2 and not zp: e.append(f"區 {z.get('id')}：兩題以上的區至少一組 zip")
        for a, b in zp:
            if a not in qs or b not in qs: e.append(f"區 {z.get('id')}：zip {a}／{b} 要在本區內"); continue
            if byn[a].get("讀") != byn[b].get("讀"): e.append(f"zip {a}／{b}：讀法要相同（同機制）")
            if byn[a].get("錨") == byn[b].get("錨"): e.append(f"zip {a}／{b}：錨點要不同（換一個變數）")
        g = z.get("圖")
        if g:
            figs += 1
            if not g.get("y") or not g.get("x"): e.append(f"區 {z.get('id')}：圖要有 y 與 x")
            if not any("如圖" in byn.get(q, {}).get("題", "") for q in qs): e.append(f"區 {z.get('id')}：有圖的區至少一題寫「如圖」")
    if not figs: e.append("整張卷至少一區有圖")
    return e

def check(p):
    if p.get("全卷"): return check_full(p)
    err = PL.lineage_rules(p, "calc", ROOT)
    it, cc = p.get("items", []), p.get("calc", [])
    if len(it) != 20: err.append(f"非選要 20 題，現在 {len(it)} 題")
    if [x.get("n") for x in it] != list(range(1, len(it) + 1)): err.append("題號要是 1–20 依序")
    if [x.get("族") for x in it] != TT[:len(it)]: err.append("第 n 格的族 ≠ TT 第 n 題的族（F1 F1 F2 F3 F4 F4 F5 F5 F7 F8 F8 F6 F9 F10 F10 F11 F11 F12 F13 F13）")
    if [x.get("n") for x in cc] != ["計一", "計二"]: err.append("計算題要剛好兩題：計一、計二")
    err += zone_rules(p, it)
    cnt = {k: sum(1 for x in it if re.match(k + r"\d", str(x.get("母", "")))) for k in SRCN}
    if cnt != SRCN: err.append(f"供題比例要 P₁ 7／TT 7／TSn 6（母 欄位寫 PR01、TT02、TSn08…），現在 {cnt}")
    for x in it + cc:
        k = f"{x.get('n')}"; e = []
        for f in ("族", "母", "讀", "錨", "題", "式", "答"):
            if f not in x: e.append(f"缺 {f}")
        if "選" in x: e.append("微積分不出選擇題：拿掉 選")
        if x.get("讀"): e += PL.ask_rules(x["讀"])
        an = x.get("錨", [])
        e += PL.core_rules(x, an)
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

L = ["# 資料驗收｜微積分 P₂（data/calc/p2_NN.json）與全卷（data/calc/full_<P1|TT|TSn>_NN.json）", ""]
bad_total = 0; todo = []
files = sorted(f for f in os.listdir(D) if re.fullmatch(r"(p2|full_(?:P1|TT|TSn))_\d{2}\.json", f)) if os.path.isdir(D) else []
if not files: L.append("還沒有卷：等 ChatGPT 放 data/calc/p2_01.json")
for f in files:
    raw = open(os.path.join(D, f), "rb").read(); h = hashlib.sha256(raw).hexdigest()[:16]
    stem = "calc_" + (f[:-5].upper() if f.startswith("p2_") else f[:-5].replace("full_", "FULL_"))
    shaf = os.path.join(OUT, stem + ".sha")
    same = os.path.exists(shaf) and open(shaf).read().strip() == h and os.path.exists(os.path.join(OUT, stem + ".pdf"))
    if same: L.append(f"- ✓ {f}　已印：packs/calc/卷/{stem}.pdf"); continue   # 已印過的舊卷不再驗新規則
    try: p = json.loads(raw); err = check(p)
    except Exception as ex: err = [f"JSON 讀不了：{ex}"]
    if err:
        bad_total += 1; L.append(f"- ✗ {f}"); L += [f"  - {x}" for x in err]; continue
    todo.append((f, p, stem, h, raw))
    if not RENDER: L.append(f"- ✓ {f}　通過，等待排版")
for f, p, stem, h, raw in (todo if RENDER else []):
    pages = p2calc.render(p, OUT, stem)
    open(os.path.join(OUT, stem + ".sha"), "w").write(h + "\n"); open(os.path.join(OUT, stem + "_filled.json"), "wb").write(raw)
    note = PL.page_note(pages); bad_total += bool(note)
    L.append(f"- {'✗' if note else '✓'} {f}　已印：packs/calc/卷/{stem}.pdf（{pages} 頁{('，' + note) if note else ''}）")
L += ["", "全部通過" if not bad_total else f"{bad_total} 張卷要修"]
open(os.path.join(REP, "data_calc.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
if not RENDER: print(f"TODO={len(todo)}")
sys.exit(1 if bad_total else 0)
