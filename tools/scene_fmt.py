# 最小場景排成 @ 模組（總則 2.0.3）：人類在 ▶ 呼叫點呼叫 @決策點；@程式 由程式呼叫
def scene_code(sc):
    L = [f"# 世界：{sc['世界']}", f"# 卷：{sc['卷']}"] + ([f"# 形式：{sc['形式']}"] if sc.get("形式") else []) + ([f"# 互動：{sc['互動來源']}"] if sc.get("互動來源") else []) + [""]
    for st in sc["站"]:
        name = st["站"].split("：")[-1]
        qs = ", ".join(st["題"])
        L.append(f"{st['@']}" + (f"    # ▶ {st['▶']}" if st["▶"] != "—" else "    # 程式呼叫") + (f"｜總呼叫 {st['總呼叫']}" if st.get("總呼叫") else ""))
        if not st["題"] and st["角色"] != "引擎" and st.get("機制"):
            L[-1] += "｜這張卷沒有題落在這站"; L.append(""); continue
        it = st.get("互動")
        if it:
            L += [f"普通人：{it['普通人']}", f"訓練有素：問 AI「{it['問AI']}」",
                  f"  AI 呼叫 {name}({qs})：{it['AI說']}", f"  動作：{st['動作']}", f"差距：{it['差距']}"]
        else:
            L.append(f'def {name}({qs}): return {{"動作": "{st["動作"]}"}}')
        notes = []
        if st.get("介入"): notes.append("介入：" + "、".join(st["介入"]))
        if st.get("備註"): notes.append(st["備註"])
        if notes: L.append("    # " + "；".join(notes))
        L.append("")
    return "\n".join(L).rstrip()


# ── 依機制對應：任何一張卷的題目落在哪一站（題號只對參考卷，別張卷照區名／族／知識面對應）──
import os, re, sys, importlib
_R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
_C6 = None
def _chem6_faces():
    global _C6
    if _C6 is None:
        sys.path.insert(0, os.path.join(_R, "src", "chem6"))
        CMAP = {"P1": {"I": "6A", "II": "6F", "III": "6B", "IV": "6D", "V": "6E", "VI": "6C"},
                "TTa": {k: k for k in ["6A", "6B", "6C", "6D", "6E", "6F", "6G"]},
                "TSn": {"I": "6B", "II": "6C", "III": "6C", "IV": "6D", "V": "6D", "VI": "6E", "VII": "6G"}}
        _C6 = {"P1": {"II-1": "6E", "II-2": "6D"}, "TTa": {}, "TSn": {}}
        for tag, mod in (("P1", "p1data"), ("TTa", "ttadata"), ("TSn", "tsndata")):
            M = importlib.import_module(mod)
            for z in M.ZONES:
                ids = z.get("ids") or list(range(z["qs"][0], z["qs"][1] + 1))
                for i in ids: _C6[tag][str(i)] = CMAP[tag][z["id"]]
    return _C6

def face(subj, it):
    if subj == "calc": return it.get("族", "")
    if subj == "chem6":
        m = re.match(r"(P₁|P1|TTa|TSn)\s*(?:Q)?\s*([α\w-]+?)′?$", str(it.get("母", "")).strip())
        if not m: return ""
        tag = {"P₁": "P1"}.get(m.group(1), m.group(1)); n = m.group(2)
        n = n if n.startswith(("α", "II")) else str(int(n))
        return _chem6_faces()[tag].get(n, "")
    return ""

def map_paper(sc, items, subj, zones=None):
    """回傳 {站: [題號]} 與沒有站的題。機制寫法：'F10'、'6B'，或 '*:字|字'（題幹或讀法含其中一字）；'!*:字|字' 是優先規則，最先比。先比優先規則，再比含字的，最後比面。"""
    out = {st["站"]: [] for st in sc["站"]}; miss = []
    for it in items:
        q = f"Q{it['n']:02d}" if isinstance(it["n"], int) else str(it["n"])
        text = f"{it.get('題', '')} {it.get('讀', '')}"; f = face(subj, it) or next((z['id'] for z in (zones or []) if it['n'] in z.get('qs', [])), ''); hit = None
        for st in sc["站"]:                                     # 先比「!」優先規則：專門搶回會被前面的站先吃掉的題
            for m in st.get("機制", []):
                if m.startswith("!") and any(w and w in text for w in m[1:].split(":", 1)[1].split("|")): hit = st["站"]; break
            if hit: break
        for st in ([] if hit else sc["站"]):
            for m in st.get("機制", []):
                if m.startswith("!"): continue
                if ":" in m:
                    fc, kws = m.split(":", 1)
                    if fc in ("*", f) and any(w and w in text for w in kws.split("|")): hit = st["站"]; break
            if hit: break
        if not hit:
            hit = next((st["站"] for st in sc["站"] for m in st.get("機制", []) if ":" not in m and not m.startswith("!") and m == f), None)
        (out[hit].append(q) if hit else miss.append(q))
    return out, miss


# ── 每張卷自己的最小場景：同一組站，題號換成這張卷的 ──
def scene_for_paper(sc, R, subj, stem):
    import copy, json as _j
    ov = os.path.join(R, "packs", subj, "卷", stem + "_場景.json")
    if sc.get("卷") == stem and not os.path.exists(ov): return dict(sc, 互動來源="參考卷")
    p = os.path.join(R, "packs", subj, "卷", stem + "_filled.json")
    if sc.get("卷") != stem and not os.path.exists(p): return None
    if os.path.exists(p):
        d = _j.load(open(p)); m, miss = map_paper(sc, d["items"] + d.get("nonchoice", []) + d.get("calc", []), subj, d.get("zones"))
    else:
        m, miss = {st["站"]: st["題"] for st in sc["站"]}, []
    out = copy.deepcopy(sc); out["卷"] = stem
    O = _j.load(open(ov))["站"] if os.path.exists(ov) else {}
    out["互動來源"] = "這張卷專屬" if O else "共同骨架（這張卷的互動待寫）"
    for st in out["站"]:
        st["題"] = m.get(st["站"], [])
        st.pop("介入", None)                                    # 介入題號屬於參考卷，換卷就不沿用
        if re.search(r"Q\d", st.get("備註", "")): st.pop("備註")
        o = O.get(st["站"])
        if o:
            st["▶"] = o["▶"]; st["動作"] = o.get("動作", st["動作"])
            st["互動"] = {x: o[x] for x in ("普通人", "問AI", "AI說", "差距")}
    n = sum(len(v) for v in m.values()); ne = sum(len(st["題"]) for st in out["站"] if st["角色"] == "引擎")
    out["結果"] = f"這張卷 {n} 題落在 {sum(1 for st in out['站'] if st['題'])} 站：{n - ne} 題場景題、{ne} 題引擎題" + (f"；沒有站的題：{'、'.join(miss)}（寫自動改版）" if miss else "") + "。"
    return out
