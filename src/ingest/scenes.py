"""ChatGPT 交卷時一併交的最小場景與兩段：data/<科>/p2_NN_場景.json、p2_NN_修飾現實.txt
複製到 packs/<科>/卷/<科>_P2_NN_場景.json、_修飾現實.txt（作答即出場景）。只複製，不改內容。"""
import os, re, sys, json, shutil
SRC, R = sys.argv[1], sys.argv[2]
for s in ("calc", "chem6", "chem7", "chem8", "bio"):
    d = os.path.join(SRC, s)
    if not os.path.isdir(d): continue
    for f in sorted(os.listdir(d)):
        m = re.fullmatch(r"p2_(\d+)_(場景\.json|修飾現實\.txt)", f)
        if not m: continue
        od = os.path.join(R, "packs", s, "卷"); stem = f"{s}_P2_{m[1]}"
        if not os.path.exists(os.path.join(od, stem + ".pdf")): print(f"略過 {s}/{f}：卷還沒排版"); continue
        dst = os.path.join(od, stem + ("_場景.json" if f.endswith(".json") else "_修飾現實.txt"))
        if os.path.exists(dst): print(f"略過 {s}/{f}：這張卷已經有了，不覆蓋"); continue
        if f.endswith(".json"):
            try: o = json.load(open(os.path.join(d, f))); o["卷"] = stem
            except Exception as e: print(f"✗ {s}/{f} 不是合法 JSON：{e}"); continue
            json.dump(o, open(os.path.join(od, stem + "_場景.json"), "w"), ensure_ascii=False, indent=1)
        else: shutil.copy(os.path.join(d, f), os.path.join(od, stem + "_修飾現實.txt"))
        print(f"✓ {s}/{f}")
