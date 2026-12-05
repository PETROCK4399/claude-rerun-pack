#!/usr/bin/env python3
"""回跑包交卷檢查：python tools/check.py <科目> <考卷.txt> <答案本.txt>
科目＝subjects/ 底下的資料夾名（bio、chem6…）。全部通過才准交卷。"""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import p2layout as PL

INTERROG = ["何", "哪", "幾", "多少", "什麼", "怎", "要不要", "是正", "誰", "嗎", "是否"]
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")

def num(s):
    m = re.search(r"([+−-]?\d[\d,]*\.?\d*)(?:\s*×\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+))?", s)
    if not m: return None
    v = float(m.group(1).replace("−", "-").replace(",", ""))
    return v * 10 ** int(m.group(2).translate(SUP)) if m.group(2) else v

def calc(expr):
    e = expr.replace(" × 10³", "e3").replace("×", "*").replace("÷", "/").replace("−", "-").replace("^", "**")
    if re.search(r"[^0-9eE.+\-*/() ,min]", e): raise ValueError(expr)
    return eval(e, {"__builtins__": {}}, {"min": min})

# 逐題最小場景開頭的新版面，以及既有 @題 開頭卷。
ITEM_NO = r"Q?\d+|II-\d|計[一二]"
ITEM_START = re.compile(rf"^\s*({ITEM_NO})\s+(?:最小場景：|@題\()")
SCENE = re.compile(rf"^\s*({ITEM_NO})\s+最小場景：(.+)$")
LEGACY_CALL = re.compile(rf'^\s*({ITEM_NO})\s+@題\((?:"([^"]*)",\s*)?\[([^\]]*)\](?:,\s*"[^"]*")*\)\s*$')
QUIZ_CALL = re.compile(r"^\s*@題Quiz\((.*)\)\s*$")
STEM = re.compile(r'^\s*"(.*)"(.*)$')

def parse_items(Q):
    """以題號分段，保留每題的完整文字供全卷檢查。"""
    lines = Q.splitlines()
    starts = [(k, m.group(1).lstrip("Q0") or "0") for k, ln in enumerate(lines) if (m := ITEM_START.match(ln))]
    ends = [k for k, _ in starts[1:]] + [len(lines)]
    items = []
    for (start, n), end in zip(starts, ends):
        block = lines[start:end]
        i = dict(n=n, text="\n".join(block), stem=None, pre="", tail="", ask="", idea=None, anchors=[])
        items.append(i)
        old = LEGACY_CALL.fullmatch(block[0])
        i["legacy"] = bool(old)
        if old:
            i["pre"], i["anchors"] = old.group(2) or "", re.findall(r'"([^"]+)"', old.group(3))
            stem = next((m for ln in block[1:] if (m := STEM.fullmatch(ln))), None)
            if stem: i["stem"], i["tail"] = stem.groups()
            continue
        if not SCENE.fullmatch(block[0]) or len(block) < 3:
            continue
        stem, quiz = STEM.fullmatch(block[1]), QUIZ_CALL.fullmatch(block[2])
        if stem: i["stem"], i["pre"] = stem.groups()
        if quiz:
            try: args = json.loads(f"[{quiz.group(1)}]")
            except ValueError: continue
            if (len(args) == 3 and isinstance(args[0], str) and isinstance(args[1], list)
                    and all(isinstance(a, str) for a in args[1]) and isinstance(args[2], str)):
                i["ask"], i["anchors"], i["idea"] = args
    return items

ZIPL = re.compile(r'#\s*for A, B in zip\(\[[^\]]*?Q?(\d+|計[一二])\], \[[^\]]*?Q?(\d+|計[一二])\]\)[^\n]*?(?:共同讀法：(.*))?$', re.M)
TODO = "（讀法待改寫）"

def zip_pairs(Q):
    """讀出舊卷 zip 註解內的共同讀法。"""
    out = {}
    for m in ZIPL.finditer(Q):
        for n in (m.group(1), m.group(2)): out[n.lstrip("0") or "0"] = (m.group(3) or "").strip()
    return out

def full_of(Q, cfg):
    """標題有「全卷」就是全卷：認出用哪份母版，回傳 config.json 的 full[母版]。"""
    title = Q.strip().splitlines()[0] if Q.strip() else ""
    if "全卷" not in title: return None
    for key, pat in (("P1", r"P₁|P1"), ("TTa", r"TTa?"), ("TSn", r"TSn?")):
        if re.search(pat + r"\s*全卷", title):
            f = dict(cfg.get("full", {}).get(key, {})); f.setdefault("label", key)
            if "n_choice" not in f: f["n_choice"] = cfg["n_choice"]; f["n_nonchoice"] = cfg["n_nonchoice"]
            return f
    return {"label": "?", "n_choice": cfg["n_choice"], "n_nonchoice": cfg["n_nonchoice"], "trace": cfg["trace"]}

def full_rules(Q):
    """全卷三條：區頭、zip、圖（格式照普生範本二）。"""
    Q = re.sub(r"(?m)^(\s*Q?(?:\d+|計[一二]))\s*\n\s*(@題\()", r"\1 \2", Q)   # PDF 轉文字時題號會自成一行
    lines = Q.splitlines(); zones, cur, loose = [], None, False
    for ln in lines:
        m = re.match(r"\s*# ─+ 區 ([^｜]+)｜[^｜]*｜for q in \[([^\]]*)\]", ln)
        if m:
            cur = dict(id=m.group(1).strip(), listed=re.findall(r"Q?(\d+|計[一二])", m.group(2)), items=[], zips=[]); zones.append(cur); continue
        m = re.match(r"\s*# for A, B in zip\(\[[^\]]*?Q?(\d+|計[一二])\], \[[^\]]*?Q?(\d+|計[一二])\]\)", ln)
        if m and cur is not None:
            pend = [m.group(1).lstrip("0"), m.group(2).lstrip("0"), len(cur["items"])]; cur["zips"].append(pend); continue
        m = ITEM_START.match(ln)
        if m:
            if cur is None: loose = True
            else: cur["items"].append(dict(n=m.group(1).lstrip("Q0"), text=ln))
        elif cur is not None and cur["items"]:
            cur["items"][-1]["text"] += "\n" + ln
    R = []
    badz = [z["id"] for z in zones if [x.lstrip("0") for x in z["listed"]] != [i["n"] for i in z["items"]]]
    R.append((12, "全卷：每題都在區裡，區頭 for q 依印出順序列題號", bool(zones) and not badz and not loose,
              "沒有區頭" if not zones else ("區頭前有題目" if loose else "、".join(badz))))
    bad = []
    for z in zones:
        if len(z["items"]) >= 2 and not z["zips"]: bad.append(f"區 {z['id']} 沒有 zip")
        for a, b, k in z["zips"]:
            pair = z["items"][k:k + 2]
            if [i["n"] for i in pair] != [a, b]: bad.append(f"zip Q{a}／Q{b} 沒有緊接在註解下"); continue
            pi = [parse_items(i["text"]) for i in pair]
            if not all(pi): bad.append(f"zip Q{a}／Q{b} 找不到 @題"); continue
            A, B_ = pi[0][0], pi[1][0]
            if A["legacy"] and B_["legacy"]:
                same_read = not any(x["pre"] or x["tail"] for x in (A, B_))
            else:
                same_read = (A["pre"], A["ask"]) == (B_["pre"], B_["ask"]) and bool(A["ask"])
            if not same_read: bad.append(f"zip Q{a}／Q{b} 讀法不同")
            elif A["anchors"] == B_["anchors"]: bad.append(f"zip Q{a}／Q{b} 錨點一樣（要換一個變數）")
    R.append((13, "全卷：兩題以上的區都有 zip，zip 兩題緊接、讀法相同、錨點不同", not bad, "；".join(bad[:6])))
    figs = [i["n"] for z in zones for i in z["items"] if re.search(r"In the figure|如圖", i["text"])]
    R.append((14, "全卷：至少一題從判讀圖出（In the figure／如圖）", bool(figs), "沒有判讀圖題"))
    return R

def main(subj, quiz_path, ans_path):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cfg = json.load(open(os.path.join(root, "subjects", subj, "config.json"), encoding="utf-8"))
    Q = open(quiz_path, encoding="utf-8").read()
    A = open(ans_path, encoding="utf-8").read()
    full = full_of(Q, cfg)
    if full:                                                     # 全卷：題數與作答串改用該母版
        cfg = dict(cfg, n_choice=full["n_choice"], n_nonchoice=full.get("n_nonchoice", 0), trace=full.get("trace"))
    out, ok = [], True
    def rule(no, name, passed, detail=""):
        nonlocal ok
        ok &= passed
        out.append(f"{'✓' if passed else '✗'} {no} {name}" + (f"：{detail}" if detail and not passed else ""))

    # 考卷
    flat = lambda t: re.sub(r"\s*\n\s*", " ", t).replace("\u2011", "-").replace("\u2010", "-")   # PDF 轉出的文字會斷行、換連字號
    its = parse_items(Q)
    need = cfg["n_choice"] + cfg["n_nonchoice"]
    rule(1, f"考卷共 {need} 題", len(its) == need, f"找到 {len(its)} 題")
    zq = zip_pairs(Q)
    nostem = [i["n"] for i in its if i["stem"] is None or re.search(r"_{3,}", i["stem"]) or re.search(r"[?？]\s*$", i["stem"])]
    rule(2, "新版面以場景開頭，第二行為引號題幹。題幹無 ___", not nostem, "、".join(nostem[:8]))
    def read_ok(i):
        if not i["legacy"]:
            return bool(i["ask"]) and not PL.ask_rules(i["ask"]) and not PL.idea_rules(i["idea"])
        if i["n"] in zq:      # zip 題：讀法只在註解行，@題 不寫第一格、題幹後不接疑問詞
            m = re.match(r'(.*)"…"(.*)$', zq[i["n"]])
            return not i["pre"] and not i["tail"] and bool(m) and bool(m.group(1)) and TODO not in m.group(1) and any(k in m.group(2) for k in INTERROG)
        return bool(i["pre"]) and i["pre"] != TODO and bool(i["tail"]) and any(k in i["tail"] for k in INTERROG)
    badread = [i["n"] for i in its if not read_ok(i)]
    rule(3, "新版面第三行 @題Quiz 依序寫疑問片語、錨點與中文切入點", not badread, "、".join(badread[:8]))
    badanc = [i["n"] for i in its if not 1 <= len(i["anchors"]) <= 2
              or (i["stem"] is not None and i["stem"].count("…") + i["stem"].count("⋯") != len(i["anchors"]))]
    rule(4, "每題錨點一到兩個，題幹裡的 … 數 ＝ 錨點數", not badanc, "、".join(badanc[:8]))
    old = re.findall(r"def 讀法|(?:^|\n)\s*[A-E]\) |｜\s*[A-E]\) |(?:^|\n)\s*(?:Q?\d+|II-\d|計[一二])\s+題Quiz｜", Q)
    rule(15, "新版面：不印 def 讀法()、選項不加 A) B) 字母、題號後不寫 題Quiz｜", not old, f"找到 {len(old)} 處舊寫法")
    rule(5, "卷上沒有正解（無 \"答\":、∴）", '"答":' not in Q and "∴" not in Q)

    # 答案本
    items = re.findall(r'@題\("P[₁₂] ?(Q\d+|II-\d)",\s*\[([^\]]*)\]', flat(A))
    byq = {}
    for qn, b in re.findall(r'@題\("P[₁₂] ?Q(\d+)".*?"答":\s*"([A-E])"', A, re.S): byq[int(qn)] = b
    rule(6, f"答案本選擇題 {cfg['n_choice']} 題", len(byq) == cfg["n_choice"], f"找到 {len(byq)} 題")
    if cfg["trace"]:
        diff = [f"Q{n:02d} {byq.get(n, '?')}≠{t}" for n, t in enumerate(cfg["trace"], 1) if byq.get(n) != t]
        rule(7, "第 n 題正解字母 == 作答串第 n 個字母", not diff, "；".join(diff[:8]))
    else:
        out.append("· 7 這份母版的原鍵不在 config，正解字母請人工對母版")
    qa = [sorted(i["anchors"]) for i in its]
    aa = [sorted(re.findall(r'"([^"]+)"', it[1])) for it in items]
    rule(8, "答案本錨點 == 考卷錨點", qa[:len(aa)] == aa and len(aa) == len(qa),
         f"第 {next((i+1 for i,(x,y) in enumerate(zip(qa,aa)) if x!=y), '?')} 題不同")
    blocks = re.split(r'(?=@題\("P[₁₂])', A)[1:]
    noflag = [i + 1 for i, b in enumerate(blocks) if not re.search(r"⚑|預測", b)]
    rule(9, "每題都有 ⚑ 預測錯配", not noflag, f"缺：{noflag[:8]}")
    if cfg["ring"]:
        types = re.findall(r"⚑ [^=]*= ?([^（(\s]+)", A)
        off = sorted({t for t in types if t not in cfg["ring"]})
        rule(10, "⚑ 錯誤類型都在契約環內", not off, "、".join(off))
    if cfg["require_formula"]:
        bad = []
        for i, b in enumerate(blocks):
            m = re.search(r'"值":\s*"([^"]+)"', b); f = re.search(r"\+ 式 = (.+?)(?:　|$)", b, re.M)
            if not m or not f: bad.append(f"第{i+1}題缺式"); continue
            try:
                v, w = calc(f.group(1)), num(m.group(1))
                if w is None or abs(v - w) > 0.012 * max(abs(w), 1e-9) + 1e-9: bad.append(f"第{i+1}題 式={v:.4g} 值={m.group(1)}")
            except Exception: bad.append(f"第{i+1}題式算不出")
            for fl in re.findall(r"⚑ 選 [A-E][^\n]*?› 刪去 ([^　\n]+)　≙ ([^\n]+)", b):
                try:
                    v, w = calc(fl[1]), num(fl[0])
                    if w is None or abs(v - w) > 0.012 * max(abs(w), 1e-9) + 1e-9: bad.append(f"第{i+1}題誘答 {fl[0]}≠{v:.4g}")
                except Exception: bad.append(f"第{i+1}題誘答式算不出")
        rule(11, "每題 + 式 算得出 值；每個誘答式算得出卷面數值", not bad, "；".join(bad[:8]))
    if full:
        for no, name, passed, detail in full_rules(Q):
            rule(no, name, passed, detail)
    print(f"科目：{cfg['name']}" + (f"｜{full['label']} 全卷" if full else ""))
    print("\n".join(out))
    print("全部通過，可以交卷。" if ok else "有沒過的項目：修正後再跑一次，不准交卷。")
    return 0 if ok else 1

if __name__ == "__main__":
    if len(sys.argv) != 4: print(__doc__); sys.exit(2)
    sys.exit(main(*sys.argv[1:]))
