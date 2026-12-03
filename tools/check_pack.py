# 回跑包形式檢查：packs/<科>/pack.json
# 規則：欄位齊全、母版檔案存在、狀態合法；內容（回跑虛擬碼、機會產量）可以先空著，標「待填」。
# ChatGPT 必須先檢閱：資料倉庫 data/review/<科>_pack.md 第一行寫「核可」，狀態才會改成「已檢閱」。
import json, os, sys
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); SRC = sys.argv[2] if len(sys.argv) > 2 else None
NEED = ("科", "名", "狀態", "檢閱", "母版", "母版文字", "回跑虛擬碼", "機會產量", "卷", "自動改版")
OK_STATE = ("待 ChatGPT 檢閱", "已檢閱", "填寫中", "完成")
L = ["# 回跑包形式檢查", ""]; bad = 0
_tp = os.path.join(R, "packs", "總呼叫.json"); TOP = {d["@"] for d in json.load(open(_tp))["決策點"]} if os.path.exists(_tp) else set()
for s in sorted(os.listdir(os.path.join(R, "packs"))):
    p = os.path.join(R, "packs", s, "pack.json")
    if not os.path.exists(p): continue
    e, note = [], []
    try: k = json.load(open(p))
    except Exception as ex: e.append(f"pack.json 讀不進來：{ex}"); k = {}
    for f in NEED:
        if f not in k: e.append(f"缺 {f}")
    if k.get("科") != s: e.append(f"科 要寫 {s}")
    if k.get("狀態") not in OK_STATE: e.append("狀態 只能是 " + "／".join(OK_STATE))
    if len(k.get("母版", [])) != 3: e.append("母版要三份（P₁、TT、TSn）")
    for m in k.get("母版", []) + [{"id": "文字", "檔": k.get("母版文字", "")}]:
        if not os.path.exists(os.path.join(R, m.get("檔", ""))): e.append(f"母版 {m.get('id')} 檔案不存在：{m.get('檔')}")
    if not os.path.isdir(os.path.join(R, k.get("卷", "").rstrip("/"))): e.append("卷 資料夾不存在")
    if not os.path.exists(os.path.join(R, k.get("自動改版", ""))): e.append("自動改版 檔案不存在")
    if any("改版紀錄(" in l for l in k.get("回跑虛擬碼", [])): e.append("回跑虛擬碼只能寫自動改版，不能寫人類的改版紀錄")
    if not k.get("回跑虛擬碼"): note.append("回跑虛擬碼：待填")
    if not k.get("機會產量"): note.append("機會產量：待填")
    sc = k.get("最小場景")   # 總則 2.0.3：每題剛好落在一站、角色合法
    if not isinstance(sc, dict): note.append("最小場景：待填")
    else:
        for f in ("世界", "卷", "站", "結果"):
            if not sc.get(f): e.append(f"最小場景 缺 {f}")
        seen = []
        for st in sc.get("站", []):
            for f in ("站", "題", "角色", "@", "▶", "動作"):
                if f == "題" and st.get("機制"): continue   # 依機制對應的站可以在參考卷上落空
                if not st.get(f): e.append(f"最小場景 {st.get('站', '?')} 缺 {f}")
            if sc.get("形式") and st.get("角色") == "場景" and not all((st.get("互動") or {}).get(x) for x in ("普通人", "問AI", "AI說", "差距")):
                e.append(f"最小場景 {st.get('站', '?')} 缺理想化互動（普通人、問AI、AI說、差距）")
            if st.get("角色") not in ("場景", "引擎"): e.append(f"最小場景 {st.get('站', '?')} 角色只能是 場景／引擎（介入題另列在 介入）")
            if (st.get("角色") == "引擎") != (st.get("@") == "@程式"): e.append(f"最小場景 {st.get('站', '?')} 引擎站用 @程式，場景站用人類的 @決策點")
            if not set(st.get("介入", [])) <= set(st.get("題", [])): e.append(f"最小場景 {st.get('站', '?')} 介入題要在本站的題裡")
            if TOP and st.get("總呼叫") not in TOP: e.append(f"最小場景 {st.get('站', '?')} 的總呼叫要是 packs/總呼叫.json 裡的 @：{st.get('總呼叫')}")
            seen += st.get("題", [])
        if len(seen) != len(set(seen)): e.append("最小場景 有題目落在兩站")
        fj = os.path.join(R, k.get("卷", ""), f"{sc.get('卷', '')}_filled.json")
        if os.path.exists(fj):
            fd = json.load(open(fj)); want = {f"Q{q:02d}" for z in fd.get("zones", []) for q in z["qs"]} | {str(x.get("n")) for x in fd.get("nonchoice", [])}
            if set(seen) != want: e.append(f"最小場景 沒有涵蓋整份卷：少 {sorted(want - set(seen))}，多 {sorted(set(seen) - want)}")
        names = {st.get("站") for st in sc.get("站", [])}; dd = os.path.join(R, k.get("卷", ""))
        for fn in sorted(os.listdir(dd)) if os.path.isdir(dd) else []:
            if fn.endswith("_場景.json"):
                ov = json.load(open(os.path.join(dd, fn)))
                for n, o in ov.get("站", {}).items():
                    if n not in names: e.append(f"{fn}：沒有這一站「{n}」")
                    for x in ("▶", "普通人", "問AI", "AI說", "差距"):
                        if not o.get(x): e.append(f"{fn}：{n} 缺 {x}")
        note.append(f"最小場景：{len(sc.get('站', []))} 站、{len(seen)} 題（介入 {sum(len(st.get('介入', [])) for st in sc.get('站', []))}）")
    if SRC:   # ChatGPT 的檢閱
        rv = os.path.join(SRC, "data", "review", f"{s}_pack.md")
        first = open(rv).readline().strip() if os.path.exists(rv) else ""
        if first.startswith("核可"):
            if k.get("狀態") == "待 ChatGPT 檢閱": k["狀態"] = "已檢閱"; json.dump(k, open(p, "w"), ensure_ascii=False, indent=1)
            note.append("ChatGPT：核可")
        elif first: note.append(f"ChatGPT：{first}")
        else: note.append("ChatGPT：還沒檢閱")
    bad += bool(e)
    L += [f"## {'✗' if e else '✓'} {k.get('名', s)}｜{k.get('狀態', '?')}", *[f"- ✗ {x}" for x in e], *[f"- {x}" for x in note], ""]
os.makedirs(os.path.join(R, "reports"), exist_ok=True); open(os.path.join(R, "reports", "packs.md"), "w").write("\n".join(L))
print("\n".join(L)); sys.exit(1 if bad else 0)
