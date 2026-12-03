# 驗收 ChatGPT 餵來的資料：data/<科目>/meta.json + items.json。只讀資料、只寫 reports/。
import json, os, re, sys, ast, operator as op
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import p2layout as PL
SRC, OUT = sys.argv[1], sys.argv[2]          # SRC＝資料倉庫的 data/，OUT＝本倉庫 reports/
OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv, ast.Pow: op.pow, ast.USub: op.neg}
def calc(s):                                   # 只准數字、四則、次方、括號、min/max
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS: return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("min", "max"): return {"min": min, "max": max}[n.func.id](*map(ev, n.args))
        raise ValueError("不准的寫法")
    return ev(ast.parse(s.replace("×", "*").replace("÷", "/").replace("^", "**").replace("−", "-"), mode="eval").body)
NEED = ["讀", "題", "選", "鎖", "誘", "旗"]
SUBJ, MOTHER = ("chem6", "bio"), ("P1", "TT", "TSn")   # 只有 6 套母版：2 科 × 3 種
os.makedirs(OUT, exist_ok=True); bad_total = 0
for subj in sorted(os.listdir(SRC)):
    d = os.path.join(SRC, subj)
    if not os.path.isfile(os.path.join(d, "meta.json")): continue
    if subj not in SUBJ:
        open(os.path.join(OUT, f"data_{subj}.md"), "w").write(f"# 資料驗收｜{subj}\n\n✗ 科目 {subj} 不在 {SUBJ} 內，整包不收\n"); bad_total += 1; continue
    meta = json.load(open(os.path.join(d, "meta.json"))); items = json.load(open(os.path.join(d, "items.json")))
    L = [f"# 資料驗收｜{meta.get('title', subj)}", "", f"題數 {len(items)}（選擇題目標 {meta.get('n_choice')}）", ""]
    seen, bad = set(), 0
    for it in items:
        key = f"{it.get('母版', '?')}-Q{it.get('n', '?')}"; err = []
        if it.get("母版") not in MOTHER: err.append(f"母版 {it.get('母版')} 不在 P1／TT／TSn 內")
        if key in seen: err.append("題號重複")
        seen.add(key)
        err += [f"缺 {k}" for k in NEED if k not in it]
        anchors = re.findall(r"\{([^}]+)\}", it.get("題", ""))
        if not 1 <= len(anchors) <= 2: err.append(f"錨點 {len(anchors)} 個（要 1–2 個）")
        if anchors != it.get("鎖", anchors): err.append("鎖 ≠ 題幹的 {錨點}")
        n_opt = len(it.get("選", []))
        letters = "ABCDE"[:n_opt]
        ans = it.get("答") or (meta["trace"][it["n"] - 1] if it.get("母版") == "P1" and isinstance(it.get("n"), int) and it["n"] <= len(meta["trace"]) else None)
        if ans and ans not in letters: err.append(f"答 {ans} 不在選項內")
        if it.get("誘") and it["誘"] not in letters: err.append("誘答字母不在選項內")
        if ans and it.get("誘") == ans: err.append("誘答 = 正解")
        if meta.get("ring") and it.get("旗") not in meta["ring"]: err.append(f"⚑ {it.get('旗')} 不在契約環")
        if meta.get("require_formula") and it.get("式"):
            try: calc(it["式"])
            except Exception as e: err.append(f"式算不出來：{it['式']}")
        if it.get("讀"): err += PL.ask_rules(it["讀"])
        bad += bool(err)
        L.append(("- ✗ " if err else "- ✓ ") + key + ("　" + "；".join(err) if err else ""))
    L += ["", "全部通過" if not bad else f"{bad} 題要修"]
    open(os.path.join(OUT, f"data_{subj}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L)); bad_total += bad
sys.exit(1 if bad_total else 0)
