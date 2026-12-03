# 重寫 packs/README.md：每科一個回跑包（pack.json）＋卷（卷 PDF、答案、填好的母版）
import json, os, re, sys
R = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."); P = os.path.join(R, "packs")
NAME = {"bio": "普生", "chem6": "普化 Ch6", "chem7": "普化 Ch7", "chem8": "普化 Ch8", "calc": "微積分"}
L = ["# 多重回跑包", "", "拿卷請開[水龍頭](https://petrock4399.github.io/claude-rerun-pack/packs/)。", "", "原有兩包：[突變引擎 DLC｜七科 TTb](https://claude.ai/artifact/HVQtbmcEPWT34G1Ju8LPNh)、[普生四卷圖文](../index.html)。以下每科一包：pack.json 記母版、回跑虛擬碼、機會產量；卷/ 由驗收流程自動堆入。", "", "卷冊、最小場景跟著段考換、@ 紀錄與 AI 樣本的規則：見[卷冊與場景規則](卷冊與場景規則.md)。", ""]
for s in sorted(d for d in os.listdir(P) if os.path.isdir(os.path.join(P, d))):
    pj = os.path.join(P, s, "pack.json"); k = json.load(open(pj)) if os.path.exists(pj) else None
    L.append(f"## {NAME.get(s, s)}" + (f"｜[{k['名']}]({s}/README.md)｜{k['狀態']}" if k else "｜（只有卷）")); L.append("")
    if k:
        L.append("母版：" + "、".join(f"[{m['id']}](../{m['檔']})" for m in k["母版"]) + f"｜回跑虛擬碼：{'有' if k['回跑虛擬碼'] else '待填'}｜機會產量：{len(k['機會產量']) or '待填'}｜最小場景：{(str(len(k['最小場景']['站'])) + ' 站') if isinstance(k.get('最小場景'), dict) else '待填'}"); L.append("")
    d = os.path.join(P, s, "卷"); fs = os.listdir(d) if os.path.isdir(d) else []
    stems = sorted({f[:-4] for f in fs if f.endswith(".pdf") and not f.endswith("_answers.pdf")}, reverse=True)
    if stems:
        L += ["| 卷 | 答案 | 填好的母版 |", "|---|---|---|"]
        for t in stems:
            ans = next((f for f in (t + "_key.txt", t + "_answers.pdf") if f in fs), None); fil = t + "_filled.json" if t + "_filled.json" in fs else None
            L.append(f"| [{t}]({s}/卷/{t}.pdf) | " + (f"[答案]({s}/卷/{ans})" if ans else "—") + " | " + (f"[json]({s}/卷/{fil})" if fil else "—") + " |")
        L.append("")
open(os.path.join(P, "README.md"), "w").write("\n".join(L)); print("\n".join(L))
